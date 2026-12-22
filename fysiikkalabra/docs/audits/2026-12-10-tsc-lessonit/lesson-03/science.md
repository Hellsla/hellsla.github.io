VERDICT: PASS

## Blocking

None. Both round-1 blocking items are fixed:
1. Pixel size (Challenge step 3): "the side of a pixel is about 90 times longer ... about 8000 times the area". 35 786/400 = 89.5, 89.5² = 8004. Correct, and "with the same camera" is stated.
2. Temperature control: "Between the satellite and space, heat moves by radiation only ... Inside the satellite it also moves by conduction." Correct.

## Polish

- Exercise 3: 24 h / 13.918 h = 1.724, so 1.72 orbits a day. The 1.73 comes from dividing by the rounded 13.9 h. Write 1.72, or "about 1.7". Rounding only; "fewer than two" is right.
- Exercise 4 check: "uncertain by about one pixel width along the edge" puts a length where an area is meant. It could say "by a strip about one pixel wide along the edge", or "by several pixels", as the image-pair answer now does. This wording was already there in round 1 and is not new.

## Checked

Recomputed in Python with G = 6.674·10⁻¹¹, M = 5.97·10²⁴ kg, R = 6371 km:
- Exercise 3 (h = 23 000 km): r = 2.9371·10⁷ m, v = 3.68·10³ m/s, T = 5.01·10⁴ s = 13.9 h. All match the page. With the rounded v of 3.68·10³ m/s the shown T is 5.015·10⁴ s, still 5.01·10⁴. The check (between 1.54 h and 23.9 h) is right.
- Exercise 7: r = (GMT²/4π²)^(1/3) = 4.2235·10⁷ m, which rounds to 4.224·10⁷. h = 42 240 − 6371 = 35 869 km, given as 3.59·10⁴ km. The unrounded h is 35 864 km, 0.22 % above 35 786 km, so "0.2 %" holds. The sidereal-day explanation is right.
- Pattern box: (5.55·10³)²/(6.771·10⁶)³ = 9.92·10⁻¹⁴ and (8.62·10⁴)²/(4.2157·10⁷)³ = 9.92·10⁻¹⁴. The exact value is 4π²/GM = 9.91·10⁻¹⁴, so "9.9·10⁻¹⁴" is consistent. The display T² = 4π²r²/v² = 4π²r³/GM follows correctly from T = 2πr/v and v² = GM/r.
- Worked-example check: at 800 km, v = 7.45 km/s, consistent with ESA's "about 7.5 km/s" at 800 km; "a little more at 400 km" (7.67) is right.
- "Many Earth-observation sensors", "same camera" in the vocabulary, and the image pair's "uncertain by a few pixels" are all correct now.
- "Describe a change" example (forest grew from 12 km² to 15 km²) and its "Say how sure you are" follow-up are consistent; no physics issue.
- Quick re-read of the whole page: unchanged numbers still match round 1 (worked example 7.67 km/s and 92.4 min; results table; exercises 1, 2, 4, 5; the 700 km mission example; the 800 km exit ticket; the lake pair at 46 and 24 pixels, −0.88 km², −48 %). Nothing new is wrong.
- `reviews.py hash` does not apply to this TSC page (it is not a lesson id), so no content hash was recorded. This review is of the page packet given.
