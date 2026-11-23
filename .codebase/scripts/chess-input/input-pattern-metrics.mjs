// Read-only development metrics. Neither probe is part of the fly model.
import assert from 'node:assert/strict';

const bounded = value => Number.isFinite(value) && value >= 0 && value <= 1;

export function validateCutoffs(cutoffs) {
  assert(cutoffs && Number.isFinite(cutoffs.activeRate) && cutoffs.activeRate >= 0,
    'Set the active-rate cutoff before running');
  for (const field of ['minSeparation', 'maxActiveShare', 'maxShortcutScore',
    'minCellScore', 'minCellAdvantage']) {
    assert(bounded(cutoffs[field]), 'Set the cutoff between zero and one: ' + field);
  }
  assert(cutoffs.minSeparation > 0 && cutoffs.minCellScore > 0.5 && cutoffs.minCellAdvantage > 0
    && cutoffs.maxShortcutScore >= 0.5 && cutoffs.maxShortcutScore < 1
    && cutoffs.maxActiveShare < 1,
    'Require positive separation, a cell score above chance and raw input, and active-share and shortcut cutoffs that can fail');
}

function distance(left, right) {
  let change = 0, leftSize = 0, rightSize = 0;
  for (let i = 0; i < left.length; i++) {
    change += (left[i] - right[i]) ** 2;
    leftSize += left[i] ** 2;
    rightSize += right[i] ** 2;
  }
  const size = Math.sqrt(leftSize) + Math.sqrt(rightSize);
  return size === 0 ? 0 : Math.sqrt(change) / size;
}

function contrast(pairs, field) {
  const strength = new Float64Array(pairs[0].safe[field].length);
  for (const pair of pairs) {
    for (let i = 0; i < strength.length; i++) {
      strength[i] += pair.safe[field][i] - pair.unsafe[field][i];
    }
  }
  return strength;
}

function score(pairs, field, weights) {
  let wins = 0, ties = 0;
  for (const pair of pairs) {
    let difference = 0;
    for (let i = 0; i < weights.length; i++) {
      difference += weights[i] * (pair.safe[field][i] - pair.unsafe[field][i]);
    }
    if (difference > 0) wins++;
    if (difference === 0) ties++;
  }
  return { value: (wins + ties / 2) / pairs.length, wins, ties, total: pairs.length };
}

function validatePairs(pairs) {
  assert(Array.isArray(pairs), 'Expected board pairs');
  const ids = new Set(), placements = new Set(), families = new Map();
  let layout;
  for (const pair of pairs) {
    assert(typeof pair.id === 'string' && pair.id && !ids.has(pair.id), 'Missing or duplicate board id');
    assert(typeof pair.position === 'string' && pair.position && !placements.has(pair.position),
      'Missing or duplicate board position');
    assert(typeof pair.family === 'string' && pair.family && ['fit', 'test'].includes(pair.split),
      'Missing family or split');
    assert(!families.has(pair.family) || families.get(pair.family) === pair.split, 'Family crosses the split');
    ids.add(pair.id);
    placements.add(pair.position);
    families.set(pair.family, pair.split);
    for (const move of [pair.safe, pair.unsafe]) {
      layout ??= [move.cells.length, move.raw.length];
      for (const [field, length] of [['cells', layout[0]], ['raw', layout[1]]]) {
        assert(length && move[field].length === length
          && move[field].every(value => Number.isFinite(value) && value >= 0), 'Invalid ' + field + ' vector');
      }
      assert(Number.isInteger(move.pieces) && move.pieces > 0 && move.pieces <= 32, 'Invalid piece count');
    }
  }
}

export function measureInput(pairs, cutoffs) {
  validateCutoffs(cutoffs);
  validatePairs(pairs);
  const fit = pairs.filter(pair => pair.split === 'fit');
  const test = pairs.filter(pair => pair.split === 'test');
  assert(fit.length && test.length, 'Both board sets must be present');
  let cellSeparation = 1, rawSeparation = 1, cellActive = 0, rawActive = 0;
  const byBoard = [];
  for (const pair of test) {
    const cells = distance(pair.safe.cells, pair.unsafe.cells);
    const raw = distance(pair.safe.raw, pair.unsafe.raw);
    cellSeparation = Math.min(cellSeparation, cells);
    rawSeparation = Math.min(rawSeparation, raw);
    const activeShare = Math.max(...[pair.safe, pair.unsafe].map(move =>
      move.cells.filter(value => value > cutoffs.activeRate).length / move.cells.length));
    cellActive = Math.max(cellActive, activeShare);
    rawActive = Math.max(rawActive, ...[pair.safe, pair.unsafe].map(move =>
      move.raw.filter(value => value > 0).length / move.raw.length));
    byBoard.push({ id: pair.id, cellSeparation: cells, rawSeparation: raw, cellActiveShare: activeShare });
  }
  const withScalars = list => list.map(pair => ({
    safe: scalarFeatures(pair.safe), unsafe: scalarFeatures(pair.unsafe),
  }));
  function scalarFeatures(move) {
    return { brightness: [move.raw.reduce((sum, value) => sum + value, 0)], pieces: [move.pieces] };
  }
  const scalarTest = withScalars(test);
  const shortcuts = Object.fromEntries(['brightness', 'pieces'].map(field => [
    field, { higher: score(scalarTest, field, [1]), lower: score(scalarTest, field, [-1]) },
  ]));
  const shortcut = Math.max(...Object.values(shortcuts).flatMap(result =>
    [result.higher.value, result.lower.value]));
  const cells = score(test, 'cells', contrast(fit, 'cells'));
  const raw = score(test, 'raw', contrast(fit, 'raw'));
  const collision = test.some(pair => distance(pair.safe.raw, pair.unsafe.raw) === 0);
  const checks = [
    { check: 'Move separation', value: cellSeparation, cutoff: cutoffs.minSeparation,
      baseline: rawSeparation, pass: cellSeparation >= cutoffs.minSeparation },
    { check: 'Active share', value: cellActive, cutoff: cutoffs.maxActiveShare,
      baseline: rawActive, pass: cellActive <= cutoffs.maxActiveShare },
    { check: 'Strongest brain-free shortcut', value: shortcut, cutoff: cutoffs.maxShortcutScore,
      baseline: 0.5, pass: shortcut <= cutoffs.maxShortcutScore },
    { check: 'Reading a new board', value: cells.value,
      cutoff: { minScore: cutoffs.minCellScore, minLeadOverRaw: cutoffs.minCellAdvantage },
      baseline: raw.value,
      pass: !collision && cells.value >= cutoffs.minCellScore && cells.value - raw.value >= cutoffs.minCellAdvantage },
  ];
  return { fitBoards: fit.length, testBoards: test.length, byBoard, rawCollisionOnTest: collision,
    scores: { cells, raw, shortcuts }, checks, pass: checks.every(check => check.pass) };
}
