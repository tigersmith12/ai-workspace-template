const SNAPSHOT_FORMAT = 'example-state';
const SNAPSHOT_VERSION = 1;

function makeRandom(seed) {
  let state = seed >>> 0;
  return {
    next() {
      state = (Math.imul(state, 1_664_525) + 1_013_904_223) >>> 0;
      return state / 0x1_0000_0000;
    },
    getState() {
      return state;
    },
    setState(nextState) {
      if (!Number.isInteger(nextState) || nextState < 0 || nextState > 0xffff_ffff) {
        throw new TypeError('Random state must be an unsigned 32-bit integer.');
      }
      state = nextState >>> 0;
    }
  };
}

function isValidSnapshot(value) {
  return Boolean(
    value &&
    value.format === SNAPSHOT_FORMAT &&
    value.version === SNAPSHOT_VERSION &&
    Number.isInteger(value.seed) && value.seed >= 0 && value.seed <= 0xffff_ffff &&
    Number.isInteger(value.randomState) && value.randomState >= 0 && value.randomState <= 0xffff_ffff &&
    Number.isInteger(value.tick) && value.tick >= 0 &&
    Number.isInteger(value.historyLimit) && value.historyLimit > 0 &&
    Array.isArray(value.history) && value.history.length <= value.historyLimit &&
    value.history.every((item) =>
      item && Number.isInteger(item.tick) && item.tick > 0 && item.tick <= value.tick &&
      Number.isFinite(item.value) && item.value >= 0 && item.value < 1
    )
  );
}

/** Create a tiny deterministic simulation with a restorable PRNG and bounded history. */
export function createWorld(seed, historyLimit = 64) {
  if (!Number.isInteger(seed) || seed < 0 || seed > 0xffff_ffff) {
    throw new TypeError('Seed must be an unsigned 32-bit integer.');
  }
  if (!Number.isInteger(historyLimit) || historyLimit < 1) {
    throw new TypeError('History limit must be a positive integer.');
  }

  let random = makeRandom(seed);
  let tick = 0;
  let history = [];

  return {
    step(count = 1) {
      if (!Number.isInteger(count) || count < 0) {
        throw new TypeError('Step count must be a non-negative integer.');
      }
      for (let i = 0; i < count; i += 1) {
        tick += 1;
        history.push({ tick, value: random.next() });
        if (history.length > historyLimit) history.shift();
      }
    },
    snapshot() {
      return {
        format: SNAPSHOT_FORMAT,
        version: SNAPSHOT_VERSION,
        seed,
        randomState: random.getState(),
        tick,
        historyLimit,
        history: history.map((item) => ({ ...item }))
      };
    },
    restore(snapshot) {
      // Validate and prepare a copy first. A rejected snapshot leaves live state alone.
      if (!isValidSnapshot(snapshot)) throw new TypeError('Invalid state snapshot.');
      const restoredHistory = snapshot.history.map((item) => ({ tick: item.tick, value: item.value }));
      const restoredRandom = makeRandom(snapshot.seed);
      restoredRandom.setState(snapshot.randomState);

      seed = snapshot.seed;
      historyLimit = snapshot.historyLimit;
      random = restoredRandom;
      tick = snapshot.tick;
      history = restoredHistory;
    }
  };
}
