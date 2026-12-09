// Fixture of scripts/test_jaksot.py (71.1 PR 2.5s): a tiny static simulation, never published. One slider, one KaTeX label and
// one readout; no motion of its own, no text of its own to translate.
new p5((p) => {
  const W = 600, H = 400;
  let slider, readout;
  p.setup = () => {
    const root = document.getElementById('sim-root');
    p.createCanvas(W, H).parent(root);
    const row = p.createDiv().parent(root).addClass('controls');
    const lab = p.createElement('label').parent(row);
    p.createSpan('$L = $').parent(lab);
    slider = p.createSlider(1, 10, 5, 1).parent(lab);
    readout = p.createDiv().parent(root).addClass('readout');
    p.noLoop();
  };
  p.draw = () => {
    const L = Number(slider.value());
    p.background(247, 243, 236);
    p.stroke(31, 41, 51); p.strokeWeight(3); p.line(100, 200, 100 + 40 * L, 200);
    p.noStroke(); p.fill(31, 41, 51); p.textSize(20); p.textAlign(p.CENTER, p.BOTTOM); p.text('$L$', 100 + 20 * L, 180);
    readout.html('$L = ' + L + '\\,\\text{m}$');
    window.simState = { L };
  };
  window.addEventListener('input', () => p.redraw());
});
