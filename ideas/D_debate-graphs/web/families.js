/* ---------- step 3: uneven trees ---------- */
(() => {
  const F = DATA.fam; if (!F) return;
  const R = F.res.families, h = Array.from({ length: 64 }, (_, i) => i + 1);
  const names = ['regular-4', 'binomial', 'spike-0.2', 'spike-0.02', 'regular-8'];
  const col = { 'regular-4': C.ink, 'binomial': C.s3, 'spike-0.2': C.s2, 'spike-0.02': C.s1, 'regular-8': C.s7 };
  const end = { 'spike-0.2': 'average 3 (three families)', 'spike-0.02': 'average 2.1', 'regular-8': 'average 7' };
  legend('lg-fam', names.map(n => [col[n], n]));
  lines($('c-fam'), { aria: 'Line chart on log scales: average guarantee against budget for five families of tree. The three families with average branching 3 lie on top of each other and fall from about 1 to 0.035. The sparse family with average 2.1 falls much faster, to 0.004. The dense family with average 7 barely falls, from 1.7 to 0.78.',
    x: [1, 64], y: [.003, 2.5], xlog: 1, ylog: 1, r: NARROW ? 24 : 170, xt: [1, 2, 5, 10, 20, 30, 64], yt: [.01, .1, 1], xl: 'budget h (reveals per debater)', yl: 'average guarantee',
    series: names.map(n => ({ x: h, y: F.curves[n]['0.35'], c: col[n], end: NARROW ? null : end[n] })),
    hx: h, tip: i => `<b>budget ${h[i]}</b><br>` + names.map(n => `<i style="background:${col[n]}"></i>${n}: ${F.curves[n]['0.35'][i].toPrecision(2)}`).join('<br>') });
  const ex = (n, s) => R[n]['sigma=' + s], fx = x => x == null ? 'no promise' : x.toFixed(2), ci = a => `${a[0].toFixed(2)} (${a[1].toFixed(2)} to ${a[2].toFixed(2)})`;
  table('t-fam', ['family', 'link strength σ', 'promised by the theorem', 'from average branching', 'measured, budgets 16 to 64'],
    ['0.35', '1.0'].flatMap(s => names.map(n => [n, s, fx(n === 'regular-4' ? ex(n, s).P1 : ex(n, s).P0_max_degree_8), fx(ex(n, s).P1), ci(ex(n, s).decay_exponent['16-64'])])));
  const at = (n, s) => ex(n, s).mean_O['h=64'], e64 = (n, s) => ex(n, s).decay_exponent['16-64'][0];
  $('p-fam').innerHTML = `<b>The largest fact is the wrong thing to look at.</b> That is what the classical theory leads one to expect, so this is a check and not a finding. The theorem promises the four families with an 8-link fact the same exponent, ${ex('spike-0.2', '0.35').P0_max_degree_8.toFixed(2)}. Measured, they run from ${e64('regular-8', '0.35').toFixed(2)} to ${e64('spike-0.02', '0.35').toFixed(2)}, and at budget 64 the guarantees of the three sparse ones differ by a factor ${Math.round(at('spike-0.2', '0.35') / at('spike-0.02', '0.35'))} (about ${Math.round(at('regular-8', '0.35') / at('spike-0.02', '0.35') / 10) * 10} with the dense regular-8 included, whose value is only a lower limit). With stronger links (σ = 1) the theorem makes no promise at all for these families, yet the sparse ones still improve steadily: exponents ${e64('binomial', '1.0').toFixed(2)}, ${e64('spike-0.2', '1.0').toFixed(2)} and ${e64('spike-0.02', '1.0').toFixed(2)}.`;

  // same average, different unevenness
  const hs = ['h=10', 'h=30', 'h=64'], cats = [], pts = { 'binomial': [], 'spike-0.2': [] };
  ['0.35', '1.0'].forEach(s => hs.forEach(k => { cats.push(k.replace('=', ' = '));
    for (const n in pts) { const c = ex(n, s).ratio_to_regular4[k]; pts[n].push({ m: c[0], lo: c[1], hi: c[2], name: `${n}, link strength ${s}, budget ${k.slice(2)}` }); } }));
  legend('lg-fam2', [[C.s3, 'binomial', 'dot'], [C.s2, 'spike-0.2', 'dot']]);
  dots($('c-fam2'), { aria: 'Dot chart with intervals. With weak links both uneven families are within their uncertainty of the even tree. With strong links spike-0.2 is 21 to 32 percent below the even tree and binomial about 12 percent below.',
    cats, gaps: [3], groups: [{ from: 0, to: 2, label: 'weak links, σ = 0.35' }, { from: 3, to: 5, label: 'strong links, σ = 1' }], h: 300, y: [.5, 1.35], yt: [.6, .8, 1, 1.2], yl: 'guarantee ÷ even tree', hline: 1,
    series: [{ name: 'binomial', c: C.s3, pts: pts['binomial'] }, { name: 'spike-0.2', c: C.s2, pts: pts['spike-0.2'] }] });
  const less = (n, s) => hs.map(k => Math.round((1 - ex(n, s).ratio_to_regular4[k][0]) * 100)), rng = a => `${Math.min(...a)} to ${Math.max(...a)}%`;
  $('p-fam2').innerHTML = `<b>Averaged over trees: no detectable difference with weak links, and the uneven trees do better with strong links.</b> At σ = 1 the spike-0.2 family has a guarantee ${rng(less('spike-0.2', '1.0'))} below the even tree, and the gap widens with budget; binomial is ${rng(less('binomial', '1.0'))} below, only just outside its uncertainty. So on average, unevenness does not hurt. The paper's degree-aware bound gives this direction but understates the size by a factor of three or more. For a guarantee, though, the average is the wrong summary, as the next part shows.`;

  // hubs next to the claim
  const N = F.near.hubs_next_to_claim, ks = [0, 1, 2, 3], y = s => ks.map(k => N[`sigma=${s},hubs=${k}`].ratio_to_regular4[2]), y1 = y('0.35'), y2 = y('1.0');
  legend('lg-near', [[C.s1, 'weak links, σ = 0.35'], [C.s2, 'strong links, σ = 1']]);
  lines($('c-near'), { aria: 'Line chart: guarantee relative to the even tree against the number of hubs next to the claim. With weak links it rises from 0.43 with no hub to 0.92 with one, 1.95 with two and 3.6 with three. With strong links from 0.43 to 0.70, 1.01 and 2.0.',
    x: [-.3, 3.3], y: [.35, 4.2], ylog: 1, h: 300, xt: ks, yt: [.5, 1, 2, 4], xl: "hubs among the claim's four neighbours", yl: 'guarantee ÷ even tree', hline: 1,
    series: [{ x: ks, y: y1, c: C.s1 }, { x: ks, y: y1, c: C.s1, dots: ks }, { x: ks, y: y2, c: C.s2 }, { x: ks, y: y2, c: C.s2, dots: ks }],
    hx: ks, tip: i => `<b>${ks[i]} hub${ks[i] === 1 ? '' : 's'} next to the claim</b> (${N[`sigma=0.35,hubs=${ks[i]}`].trees} tree${N[`sigma=0.35,hubs=${ks[i]}`].trees === 1 ? '' : 's'})<br><i style="background:${C.s1}"></i>σ = 0.35: ×${y1[i].toFixed(2)}<br><i style="background:${C.s2}"></i>σ = 1: ×${y2[i].toFixed(2)}` });
  const ST = F.near.single_trees['spike-0.2,sigma=0.35'];
  const rc = F.near.P2['spike-0.2,sigma=0.35'].rank_correlation_across_trees.concat(F.near.P2['spike-0.2,sigma=1.0'].rank_correlation_across_trees);
  $('p-near').innerHTML = `<b>Same rule, same average, very different guarantees.</b> Trees with no hub next to the claim have less than half the even tree's error at budget 64 (×${y1[0].toFixed(2)}). Trees with two hubs there have about twice the error with weak links (×${y1[2].toFixed(2)}) and about the same with strong links (×${y2[2].toFixed(2)}). The paper's own degree-aware bound, worked out tree by tree, ranks these trees almost exactly as measured (rank correlation ${Math.min(...rc).toFixed(2)} to ${Math.max(...rc).toFixed(2)}; less well for the other families). Tree by tree, the guarantees run from ${ST.ratio_to_regular4_min_max[0].toFixed(2)} to ${ST.ratio_to_regular4_min_max[1].toFixed(1)} times the even tree's with weak links, and ${ST['trees_more_than_1.5x_worse']} of the 32 trees are more than 1.5 times worse. For a safety guarantee it is that bad tail that counts, not the family average. Taken together with step 2: at these budgets the guarantee is set by <b>how much of the argument hangs off the first few steps around the claim</b>.`;
})();
