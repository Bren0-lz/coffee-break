const test = require('node:test');
const assert = require('node:assert/strict');
const { DatabaseSync } = require('node:sqlite');
const { createFocusSession } = require('../src/focus-session');
const { openGame, focusedMinutes, MINUTE } = require('../src/game');

function connection(t) {
  const db = new DatabaseSync(':memory:');
  t.after(() => db.close());
  return {
    execSync: sql => db.exec(sql),
    runSync: (sql, ...args) => {
      const { changes, lastInsertRowid } = db.prepare(sql).run(...args);
      return { changes, lastInsertRowId: lastInsertRowid };
    },
    getFirstSync: (sql, ...args) => db.prepare(sql).get(...args),
    getAllSync: (sql, ...args) => db.prepare(sql).all(...args),
    withTransactionSync(fn) {
      db.exec('BEGIN');
      try { fn(); db.exec('COMMIT'); }
      catch (error) { db.exec('ROLLBACK'); throw error; }
    },
  };
}
const start = new Date(2026, 10, 15, 12).getTime();

test('reabrir após o prazo conclui uma única sessão, mesmo com toques repetidos', t => {
  const db = connection(t);
  const game = openGame(db);
  const session = game.start('focus', 25, start);
  assert.equal(session.deadline, start + 25 * MINUTE);
  assert.equal(game.start('focus', 50, start + 10), null);
  const reopened = openGame(db);
  assert.equal(reopened.snapshot(start + MINUTE).last.deadline, start + 25 * MINUTE);
  const later = start + 2 * 60 * MINUTE;
  const result = reopened.snapshot(later);
  assert.equal(result.last.id, session.id);
  assert.equal(result.last.ended, start + 25 * MINUTE);
  assert.equal(result.xp, 25);
  assert.equal(result.coins, 50);
  assert.equal(reopened.snapshot(later).history.length, 1);
  reopened.close(result.last.id, later);
  assert.equal(reopened.snapshot(later).coins, 50);
});

test('encerramento parcial conta minutos inteiros e não encerra a próxima sessão', t => {
  const game = openGame(connection(t));
  game.start('focus', 50, start);
  const id = game.snapshot(start).last.id;
  assert.equal(focusedMinutes(game.snapshot(start).last, start + 4.5 * MINUTE), 4);
  game.close(id, start + 4.5 * MINUTE);
  game.start('focus', 15, start + 5 * MINUTE);
  game.close(id, start + 6 * MINUTE);
  const state = game.snapshot(start + 6 * MINUTE);
  assert.equal(state.last.ended, null);
  assert.equal(state.coins, 8);
  assert.equal(state.history[0].xp, 4);
});

test('a pausa dura cinco minutos e não rende XP nem aparece no histórico de foco', t => {
  const game = openGame(connection(t));
  game.start('focus', 15, start);
  game.start('break', 5, start + 15 * MINUTE);
  const state = game.snapshot(start + 20 * MINUTE);
  assert.equal(state.xp, 15);
  assert.equal(state.last.kind, 'break');
  assert.equal(state.last.ended, start + 20 * MINUTE);
  assert.equal(state.history.length, 1);
});

test('compras consomem saldo uma vez e exigem o nível anterior', t => {
  const game = openGame(connection(t));
  game.buy(1);
  assert.equal(game.snapshot(start).stage, 0);
  game.start('focus', 120, start);
  const later = start + 120 * MINUTE;
  game.snapshot(later);
  game.buy(2);
  assert.equal(game.snapshot(later).stage, 0);
  game.buy(1);
  game.buy(1);
  assert.equal(game.snapshot(later).coins, 190);
  game.buy(2);
  assert.equal(game.snapshot(later).coins, 40);
  assert.equal(game.snapshot(later).stage, 2);
});

test('histórico usa sete dias do calendário local e preserva o saldo anterior', t => {
  const game = openGame(connection(t));
  const oldest = new Date(2026, 10, 9).getTime();
  game.start('focus', 15, oldest - 16 * MINUTE);
  game.start('focus', 15, oldest);
  const state = game.snapshot(start);
  assert.equal(state.xp, 30);
  assert.equal(state.history.length, 1);
  assert.equal(state.history[0].started, oldest);
});

test('proteções usam o ID e o prazo salvos e são liberadas no fim da sessão', async t => {
  const game = openGame(connection(t));
  const calls = [];
  const focus = createFocusSession(game, {
    async start(id, deadline, silence, pin) {
      calls.push(['start', id, deadline, silence, pin, game.snapshot(start).last?.id]);
    },
    async reconcile(id) { calls.push(['reconcile', id]); },
  }, () => {});
  const options = { silence: true, pin: true };
  const { last } = focus.start(25, start, options);
  focus.start(25, start + MINUTE, options);
  const end = focus.refresh(start + 25 * MINUTE);
  assert.equal(end.xp, 25);
  assert.deepEqual(calls, [
    ['start', last.id, start + 25 * MINUTE, true, true, last.id],
    ['reconcile', last.id],
    ['reconcile', null],
  ]);
});

test('uma resposta antiga do Android não volta a exibir proteção após o fechamento', async t => {
  const game = openGame(connection(t));
  let finishStart;
  const reported = [];
  const focus = createFocusSession(game, {
    start: () => new Promise(resolve => { finishStart = resolve; }),
    reconcile: async () => ({ pinActive: false }),
  }, status => reported.push(status));

  const { last } = focus.start(15, start, { silence: false, pin: true });
  game.close(last.id, start + MINUTE);
  focus.refresh(start + MINUTE);
  finishStart({ pinActive: true });
  await Promise.resolve();

  assert.deepEqual(reported, [{ pinActive: false }]);
});

test('uma falha do módulo mantém o relógio e pode ser recuperada na próxima consulta', async t => {
  const game = openGame(connection(t));
  const reported = [];
  const focus = createFocusSession(game, {
    async start() { throw new Error('Serviço indisponível'); },
    async reconcile() { return { silenceActive: false }; },
  }, status => reported.push(status));

  const { last } = focus.start(15, start, { silence: true, pin: false });
  await Promise.resolve();
  assert.equal(game.snapshot(start).last.id, last.id);
  assert.deepEqual(reported, [{ failed: true }]);
  await focus.reconcile();
  assert.deepEqual(reported.at(-1), { silenceActive: false });
});
