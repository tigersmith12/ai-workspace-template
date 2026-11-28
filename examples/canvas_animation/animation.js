/** Advance a simple particle without letting a stalled frame cause a huge jump. */
export function advanceParticle(particle, elapsedSeconds, height) {
  if (!particle || !Number.isFinite(particle.y) || !Number.isFinite(particle.speed)) {
    throw new TypeError('particle needs finite y and speed values');
  }
  if (!Number.isFinite(elapsedSeconds) || elapsedSeconds < 0 || !Number.isFinite(height) || height <= 0) {
    throw new RangeError('elapsed time must be non-negative and height must be positive');
  }
  const boundedDelta = Math.min(elapsedSeconds, 0.05);
  const nextY = particle.y + particle.speed * boundedDelta;
  return { ...particle, y: nextY >= height ? nextY % height : nextY };
}

/** Start one canvas animation loop. The returned function removes listeners and stops it. */
export function startCanvasAnimation(canvas, draw) {
  if (!canvas || typeof draw !== 'function') throw new TypeError('canvas and draw callback are required');
  const context = canvas.getContext('2d');
  if (!context) throw new Error('2D canvas context is not available');

  let frameId = 0;
  let previousTime = null;
  let stopped = false;

  const resize = () => {
    const bounds = canvas.getBoundingClientRect();
    const ratio = Math.max(1, window.devicePixelRatio || 1);
    canvas.width = Math.max(1, Math.round(bounds.width * ratio));
    canvas.height = Math.max(1, Math.round(bounds.height * ratio));
    context.setTransform(ratio, 0, 0, ratio, 0, 0);
  };

  const frame = (time) => {
    if (stopped) return;
    const elapsed = previousTime === null ? 0 : Math.max(0, (time - previousTime) / 1000);
    previousTime = time;
    draw(context, Math.min(elapsed, 0.05), time);
    frameId = window.requestAnimationFrame(frame);
  };

  resize();
  window.addEventListener('resize', resize);
  frameId = window.requestAnimationFrame(frame);

  return () => {
    if (stopped) return;
    stopped = true;
    window.cancelAnimationFrame(frameId);
    window.removeEventListener('resize', resize);
  };
}
