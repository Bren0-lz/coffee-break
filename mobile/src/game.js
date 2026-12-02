const MINUTE = 60_000;
const PRESETS = [
  { minutes: 15, name: 'Café Rápido' },
  { minutes: 25, name: 'Café' },
  { minutes: 50, name: 'Espresso' },
  { minutes: 90, name: 'Café Longo' },
  { minutes: 120, name: 'Expediente' },
];
const CAFES = [
  { name: 'Carrinho de café', price: 0 },
  { name: 'Café de esquina', price: 50 },
  { name: 'Café com varanda', price: 150 },
];

function focusedMinutes(session, now) {
  return Math.max(0, Math.min(session.minutes, Math.floor((now - session.started) / MINUTE)));
}

function openGame(db) {
  db.execSync(`
    CREATE TABLE IF NOT EXISTS sessions (
      id INTEGER PRIMARY KEY,
      kind TEXT NOT NULL CHECK (kind IN ('focus', 'break')),
      minutes INTEGER NOT NULL,
      started INTEGER NOT NULL,
      deadline INTEGER NOT NULL,
      ended INTEGER,
      xp INTEGER NOT NULL DEFAULT 0
    );
    CREATE UNIQUE INDEX IF NOT EXISTS one_active ON sessions ((1)) WHERE ended IS NULL;
    CREATE TABLE IF NOT EXISTS upgrades (stage INTEGER PRIMARY KEY, cost INTEGER NOT NULL);
  `);

  function close(id, now) {
    db.runSync(`UPDATE sessions SET
      ended = MAX(started, MIN(deadline, ?)),
      xp = CASE WHEN kind = 'focus'
        THEN MAX(0, MIN(minutes, CAST((? - started) / ? AS INTEGER))) ELSE 0 END
      WHERE id = ? AND ended IS NULL`, now, now, MINUTE, id);
  }

  function settle(now) {
    const due = db.getFirstSync('SELECT id FROM sessions WHERE ended IS NULL AND deadline <= ?', now);
    if (due) close(due.id, now);
  }

  function wallet() {
    const { xp } = db.getFirstSync('SELECT COALESCE(SUM(xp), 0) AS xp FROM sessions');
    const { stage, spent } = db.getFirstSync(
      'SELECT COALESCE(MAX(stage), 0) AS stage, COALESCE(SUM(cost), 0) AS spent FROM upgrades'
    );
    return { xp, coins: xp * 2 - spent, stage };
  }

  function start(kind, minutes, now) {
    const valid = kind === 'focus' ? PRESETS.some(p => p.minutes === minutes) : kind === 'break' && minutes === 5;
    if (!valid) throw new Error('Duração de sessão inválida.');
    let session = null;
    db.withTransactionSync(() => {
      settle(now);
      const deadline = now + minutes * MINUTE;
      const result = db.runSync(`INSERT INTO sessions(kind, minutes, started, deadline)
        SELECT ?, ?, ?, ? WHERE NOT EXISTS (SELECT 1 FROM sessions WHERE ended IS NULL)`,
        kind, minutes, now, deadline);
      if (result.changes > 0) session = { id: result.lastInsertRowId, deadline };
    });
    return session;
  }

  function buy(stage) {
    db.withTransactionSync(() => {
      const current = wallet();
      const item = CAFES[stage];
      if (item && stage === current.stage + 1 && current.coins >= item.price) {
        db.runSync('INSERT INTO upgrades(stage, cost) VALUES (?, ?)', stage, item.price);
      }
    });
  }

  function snapshot(now) {
    settle(now);
    const week = new Date(now);
    week.setHours(0, 0, 0, 0);
    week.setDate(week.getDate() - 6);
    const history = db.getAllSync(`SELECT * FROM sessions WHERE kind = 'focus'
      AND ended >= ? AND ended <= ? ORDER BY ended DESC, id DESC`, week.getTime(), now);
    return { ...wallet(), last: db.getFirstSync('SELECT * FROM sessions ORDER BY id DESC LIMIT 1'), history };
  }

  return { start, close, buy, snapshot };
}

module.exports = { openGame, PRESETS, CAFES, MINUTE, focusedMinutes };
