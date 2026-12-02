function createFocusSession(game, native, publishStatus) {
  let activeId = null;
  let request = 0;

  function remember(state) {
    const last = state.last;
    activeId = last?.kind === 'focus' && last.ended === null ? last.id : null;
    return state;
  }

  async function update(operation) {
    if (!native) return;
    const current = ++request;
    let status;
    try {
      status = await operation();
    } catch {
      status = { failed: true };
    }
    if (current === request) publishStatus(status);
  }

  function reconcile() {
    return update(() => native.reconcile(activeId));
  }

  function refresh(now) {
    const state = remember(game.snapshot(now));
    reconcile();
    return state;
  }

  function start(minutes, now, { silence, pin }) {
    const session = game.start('focus', minutes, now);
    const state = remember(game.snapshot(now));
    if (session && (silence || pin)) {
      update(() => native.start(session.id, session.deadline, silence, pin));
    } else {
      reconcile();
    }
    return state;
  }

  return { refresh, start, reconcile };
}

module.exports = { createFocusSession };
