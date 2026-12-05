# Budget: materials price list

A first idea of what the materials cost, from the three shops the owner
buys from: **BYKO**, **Húsasmiðjan** and **BAUHAUS**. Prices were read on
**2026-12-05** from the shops' web shops (in a headless browser). They
include VAT, are list prices for pick-up in the capital area, and will
drift. Check them before buying. BAUHAUS says it matches the lowest price
on the market ("Verðöryggi"), and a quote for the whole list may beat the
sum of list prices.

Quantities come from the model ([CUTLIST.md](../CUTLIST.md)) with about
10 % added for waste and offcuts. Labour, tools, transport to the site and
insulation / inside lining are not included.

## Summary

The cheapest suitable choice per line, mixing shops:

| Group | ISK | Notes |
|---|---:|---|
| Structural timber (framing, rafters, posts) | 177,800 | |
| Treated timber (sills, joists, ledgers, battens) | 101,900 | sills / joists only if not bought yet; battens 22 mm, see below |
| Cladding boards and linings | 183,100 | |
| Sheets (sheathing, roof deck, floor) | 355,800 | |
| Roof membrane, facade foil | 199,800 | |
| Gutter and downpipe | 37,800 | ≈ 26,600 with Húsasmiðjan's cheaper gutter |
| Fixings (joist hangers, A4 screws) | 90,400 | galvanised hangers, see below |
| Windows (2) and door | 273,500 | |
| Gravel (in bags) | 87,600 | bulk gravel would be much cheaper |
| **Priced items** | **≈ 1.51 million** | |
| **Not priced yet** | ? | green roof, flashings, roofing-grade EPDM, … (see the end) |

Big swings: thermowood cladding instead of treated pine about **+250,000**;
a second roll of facade foil **+123,000**; bulk gravel instead of bags
about **−70,000**.

## Detail

Per-metre prices are the piece price divided by its length. BYKO sells
timber cut to length in 30 cm steps (1.2–6.6 m) at a fixed price per metre;
BAUHAUS lists timber per metre.

### Structural timber (untreated)

| Item | Qty | Main choice | Price | Line | Alternatives |
|---|---:|---|---:|---:|---|
| 45×95 studs, plates, roof edge (ripped to 45×60) | 83 m | BYKO C24 45×95, 2,037 kr / 3.0 m | 679 /m | 56,400 | Húsasmiðjan C24 702 /m → 58,300; BAUHAUS C18 635 /m → 52,700 (C18, not C24) |
| 45×145 rafters, headers, fascia | 38 m | BYKO C24 45×145, 3,827 kr / 3.6 m | 1,063 /m | 40,400 | Húsasmiðjan C24 1,070 /m → 40,700; BAUHAUS C18 885 /m → 33,600 |
| 95×95 posts and braces | 50 m | BYKO A-treated 95×95, 8,748 kr / 5.4 m (no untreated 95×95 found) | 1,620 /m | 81,000 | Húsasmiðjan AB 95×95 1,645 /m → 82,300 |

### Treated timber

| Item | Qty | Main choice | Price | Line | Alternatives |
|---|---:|---|---:|---:|---|
| 100×100 sill beams + threshold beam | 21 m | BYKO A-treated 95×95 (no 100×100 found) | 1,620 /m | 34,000 | Húsasmiðjan 1,645 /m |
| 45×95 joists | 39 m | BAUHAUS treated 45×95, 3,870 kr / 6.0 m | 645 /m | 25,200 | Húsasmiðjan AB 695 /m; BYKO AB 761 /m |
| 45×45 deck ledgers | 10 m | Húsasmiðjan AB 45×45, 1,723 kr / 4.2 m | 410 /m | 4,100 | BAUHAUS 45×45 385 /m (treatment not stated) |
| Battens 22×45, both layers, skirt rails | 190 m | BYKO AB 22×45, 793 kr / 3.9 m | 203 /m | 38,600 | Húsasmiðjan AB 22×45 205 /m → 39,000; 34×45 (BYKO 326 /m) is too thick, see below |

**Battens:** none of the shops sells a 25 mm treated batten, so the model
now uses **AB-treated 22×45** for both layers and the skirt rails (owner,
2026-12-05; cladding 84 instead of 90).

### Cladding

| Item | Qty | Main choice | Price | Line | Alternatives |
|---|---:|---|---:|---:|---|
| Open-joint boards (model 22×120) | 345 m | BAUHAUS treated planed pine 21×120, 4.8 m | 525 /m | 181,100 | BYKO AB 22×120 562 /m → 193,900; Húsasmiðjan AB 22×120 566 /m → 195,300; BYKO thermowood pine 21×140 1,463 /m (≈ 300 m at 140 wide) → ≈ 436,000 |
| Window linings 22×80 | 4 m | ripped from the same boards | | 2,000 | |

### Sheets

| Item | Qty | Main choice | Price | Line | Alternatives |
|---|---:|---|---:|---:|---|
| Wall sheathing 18 mm (36 m²) | 15 | BYKO OSB 3 18 mm 1250 × 2500 | 8,814 | 132,200 | Húsasmiðjan OSB 3 18 mm 8,870 → 133,100; BAUHAUS pine plywood 18 mm 16,995 → 254,900 |
| Roof deck 18 mm (13.5 m²) | 6 | Húsasmiðjan roof plywood TG4 18 mm 1220 × 2440, mould-protected | 17,290 | 103,700 | BYKO WISA roof plywood TG-2 18 mm 1200 × 2400 17,495 → 105,000; OSB 18 → 52,900 (plywood is the safer base under a green roof) |
| Floor deck (model 22 mm, 12 m²) | 6 | Húsasmiðjan roof plywood TG4 **21 mm** 1220 × 2440 | 19,990 | 119,900 | BYKO spruce plywood TG4 21 mm 22,577 → 135,500; BYKO moisture-resistant floor chipboard P5 22 mm 600 × 2400, 8,389 → 10 sheets 83,900 (chipboard swells if it gets wet in an unheated shed) |

The model counts more panels (21 for the walls) because it treats each
offcut strip as its own sheet. The quantities here are by area plus waste.
No 22 mm plywood was found; 21 mm TG4 is the nearest.

### Roof and walls: membranes

| Item | Qty | Choice | Price | Line | Note |
|---|---:|---|---:|---:|---|
| Roof membrane | 3.5 m | BAUHAUS EPDM pond liner, 5.02 m wide × 0.8 mm, sold per metre | 21,895 /m | 76,600 | One piece covers the roof with its turn-ups. A pond liner is not a roofing product: roofing EPDM is usually 1.1–1.5 mm. None of the three shops sells roofing EPDM; ask a roofing supplier. |
| Facade foil for open joints (≈ 36 m² + overlaps) | 1 roll | BYKO **Siga Majvest 700 SOB**, 1.5 × 33 m (49.5 m²) | 123,183 | 123,200 | Made for walls with permanently open joints up to 50 mm wide and up to 40 % open, UV-resistant, with a tape edge. The model's joints are 8 mm, about 6 % open. One roll should just do; a second if the laps are generous. |

The other wall foils found are not for open joints: BYKO's Strotex
Q-Supreme (36,559, 75 m²) must be covered from the sun within a month, and
Proctorwrap within three months. Húsasmiðjan's Isola wind paper is the same.
No Tyvek UV Facade in any of the three shops.

### Gutter and downpipe

Main choice: BAUHAUS (Marley, white), one system from one shop.

| Item | Qty | Price | Line |
|---|---:|---:|---:|
| Gutter 100 mm, 3 m | 2 | 4,695 | 9,390 |
| Gutter joint 100 mm | 1 | 2,395 | 2,395 |
| End cap 100 mm | 2 | 1,395 | 2,790 |
| Outlet 100/75 | 1 | 3,095 | 3,095 |
| Gutter bracket 100 mm (galvanised) | 9 | 1,395 | 12,555 |
| Downpipe Ø75, 2.5 m (dark grey) | 1 | 4,195 | 4,195 |
| Downpipe bend Ø75, 45° | 2 | 1,695 | 3,390 |
| **Total** | | | **37,800** |

Alternatives:
- Húsasmiðjan: gutter 100 mm 4 m white 2,344 (two of them), joint 709,
  outlet 2,775, brackets 859 (plastic) or 895 (galvanised). Its downpipe
  didn't turn up in search. With BAUHAUS end caps and downpipe, about
  26,600. Check that the parts fit together.
- BYKO: Plastmo 100 mm 4 m 11,655, brackets 974–979, outlet 3,369, end
  caps 1,399; Lindab coloured steel gutter 12,032. Steel lasts better in
  wind and ice.

### Fixings

| Item | Qty | Choice | Price | Line | Alternatives |
|---|---:|---|---:|---:|---|
| Joist hangers 45×97 | 32 | BYKO ARRAS 45×97, hot-dip galvanised | 389 | 12,400 | Húsasmiðjan Simpson 45×92.5 559; BAUHAUS Simpson 45×108 455–505 |
| A4 stainless screws (≈ 3,000) | 15 packs | Húsasmiðjan A4 TX 4.5×60, 200 pcs | 5,200 | 78,000 | BYKO A4 deck screw 4.8×60, 1,000 pcs 27,999 → 84,000; BAUHAUS A4 4.5×60 250 pcs 9,495 → 113,900 |

⚠️ The design says all steel is A4 stainless. **No stainless joist hangers**
were found in any of the three shops: only galvanised ones. BAUHAUS does
sell Simpson A4 stainless angles (50×50×35, 455 kr). The 4 hangers at the
east end must be triple-width. The screw count is rough.

### Units

| Item | Qty | Price | Line | Note |
|---|---:|---:|---:|---|
| Window Genua 550 × 550, top-hung (BAUHAUS 1008583) | 2 | 59,995 | 120,000 | |
| Door: Palmako double door for sheds, 147 × 197 frame (BYKO 0114066), as drawn | 1 | 153,499 | 153,500 | Delivered untreated; paint before use. Single shed doors (≈ 95 × 205) cost 41,000–54,000 at Húsasmiðjan and BAUHAUS, but are much narrower. |

### Site

| Item | Qty | Choice | Price | Line | Note |
|---|---:|---|---:|---:|---|
| Gravel (strip ≈ 0.7 m³, soakaway, roof eave strip) ≈ 1.1 m³ | 80 bags | BAUHAUS granite gravel 8–11 mm, 20 kg | 1,095 | 87,600 | Húsasmiðjan 2–10 mm 25 kg 2,125; BYKO 0–16 mm 25 kg 2,275. Upper bound: bulk gravel from a local pit or haulier costs far less per m³. |

## Ways to cut the cost

Options only: none of them is chosen. Savings are rough, against the
summary above (≈ 1.51 million).

| Option | Saves (ISK) | Downside |
|---|---:|---|
| One quote for the whole list. Trade accounts often get 10–20 % off list price, and BAUHAUS says it matches the lowest price on the market. | ~100–200k | Only effort. The discount is not confirmed. |
| Build the door on site from framing timber and the cladding boards (a braced plank door) instead of the Palmako double door (153,500). | ~110k | Not insulated, no glass; seals and hanging are home-made. The model would change. |
| Bulk gravel from a local pit instead of 80 bags. | ~70k | Needs a delivery to the site, probably one load anyway. |
| Floor deck in 18 mm OSB instead of 21 mm plywood (or P5 chipboard, ~36k). | ~67k | Less stiff on the 610 joist spacing; neither likes getting wet. The floor goes in last, so this can be decided then. |
| A4 stainless screws only outside (cladding, battens); hot-dip galvanised nails for the framing, with a rented nail gun. | ~30–40k | The screw count is rough, so the saving is too. |
| Húsasmiðjan gutter parts instead of BAUHAUS (see Gutter and downpipe). | ~11k | Parts from different makers must fit together. |
| C18 instead of C24 for the framing (BAUHAUS). | ~12k | Weaker grade; the spans would need checking. |

Not recommended:

- **OSB roof deck** under the green roof (~51k): a wet deck under a leak is
  the worst place to save.
- **Thinner sheathing** (15 mm, ~23k): 18 mm was chosen to span the studs,
  up to 1.2 m apart.
- **Closed-joint cladding with a cheap foil**: the foil is ~100k cheaper,
  but overlapping boards cost about as much more, and it is more work.

Bigger savings would need design changes: home-made fixed glazing instead
of the two windows (120k; leak risk), or leaving out the green roof (not
priced yet, probably large).

## Not priced yet

- **Green roof:** root barrier (unless the membrane is root-resistant),
  drainage / protection mat, sedum mats or seed, about 0.6 m³ of substrate,
  two aluminium separation profiles (about 9.4 m). Not sold by these shops.
- **Roofing-grade EPDM** (instead of the pond liner): from a roofing
  supplier.
- **Flashings:** cap flashing (about 11 m: back and both gables), drip trim
  (about 5 m), window head and sill flashings, door flashing. Usually bent
  to measure by a sheet-metal shop (blikksmiður).
- Stainless mesh under the shed, stainless angles for the skirt rails,
  tie-downs for walls and rafters (Q-WALL-5, Q-ROOF-7), tape for the facade
  foil, the threshold flashing, hold-open hooks for the door, paint for the
  door.
- Delivery: Húsasmiðjan charges 24,900 kr per timber delivery in the
  capital area. Delivery to the site will cost more.

## Where the prices came from

All prices were read from the shops' own web shops on 2026-12-05.

- BYKO: [C24 45×95](https://byko.is/vara/burdarvidur-45x95mm-200907),
  [C24 45×145](https://byko.is/vara/burdarvidur-45x145mm-200913),
  [A 95×95](https://byko.is/vara/fura-alhef-95-x95-a-gagnv-228388),
  [AB 22×45](https://byko.is/vara/fura-alhef-22-x45-ab-gagnv-248039),
  [AB 22×120](https://byko.is/vara/fura-alhef-22-x120-ab-gagnv-248045),
  [thermowood 21×140](https://byko.is/vara/thermowood-fura-paintcut-21-x140-347168),
  [OSB 18](https://byko.is/vara/osb3-181250-x2500-mm-461284),
  [WISA roof plywood](https://byko.is/vara/thakkrossvidur-tg-2-18mm-204569),
  [spruce plywood TG4 21](https://byko.is/vara/grenikrossvidur-tg-4-211220x2440-204571),
  [floor chipboard P5](https://byko.is/vara/golfsponaplotur-p5-22600x2400-204372),
  [Siga Majvest 700](https://byko.is/vara/siga-majvest-700-sob-15-x33-m-rl-eldvarinn-b-s1d0-373724),
  [Strotex Q-Supreme](https://byko.is/vara/strotex-q-supreme-veggdukur-med-limrond-15-x50-m-rl-458382),
  [joist hanger](https://byko.is/vara/ar-bjalkaskor-45x97mm-169400),
  [A4 deck screws](https://byko.is/vara/pallaskrufa-48x60-a4-1000stk-373808),
  [door](https://byko.is/vara/utihurd-geymslu-tvofold-147x197cm-h-krossvidur-med-glugga-248195)
- Húsasmiðjan: [C24 45×95](https://www.husa.is/byggingarefni-vorur/timbur/burdarvidur/timbur-c24-he-45x95-36-pefc-70/),
  [C24 45×145](https://www.husa.is/byggingarefni-vorur/timbur/burdarvidur/timbur-c24-he-45x145-51-pefc-70/),
  [AB 95×95](https://www.husa.is/byggingarefni-vorur/pallaefni/fura-fuavarid/staurar-fuavarid/hefl-abvorn-95x95-54/),
  [OSB 18](https://www.husa.is/byggingarefni-vorur/plotur/plotur-osb/osb-3-se-125x250-18mm/),
  [sheets](https://www.husa.is/byggingarefni-vorur/plotur/),
  [gutters](https://www.husa.is/byggingarefni-vorur/thakefni-og-rennur/thakrennur/),
  [A4 screws 4.5×60](https://www.husa.is/byggingarefni-vorur/pallaefni/fylgihlutir-skrufur-ofl/skrufa-a4-tx-45x60-fl/);
  others (AB 22×45, AB 22×120, AB 45×45, TG4 21 mm) from the shop's search
  ([husa.is/leit](https://www.husa.is/leit?q=ABV%C3%96RN%2022X120)).
- BAUHAUS: [45×95 C18](https://www.bauhaus.is/burdarvidur-c18-45x95-mm-3-6-m-bergsten-timber),
  [45×145 C18](https://www.bauhaus.is/burdarvidur-c18-45x145-mm-3-6-m-froslev),
  [treated 45×95 6 m](https://www.bauhaus.is/gagnvarin-fura-heflud-45x95-mm-6-0-m-bergsten-timber),
  [45×45](https://www.bauhaus.is/grindarefni-45x45-mm-2-7-m-bergsten-timber),
  [treated 21×120](https://www.bauhaus.is/gagnvarin-fura-heflud-21x120-mm-4-8-m-bergsten-timber),
  [plywood 18](https://www.bauhaus.is/krossvidur-fura-18mm-npi-a-c-2440x1220x18mm),
  [EPDM liner](https://www.bauhaus.is/tjarnadukur-epdm-5-02mx0-8mm-verd-per-meter),
  [gutter](https://www.bauhaus.is/thakrenna-100mm-3m-hvit),
  [end cap](https://www.bauhaus.is/endalok-a-thakrennu-100mm-hvitt),
  [joint](https://www.bauhaus.is/rennusamtengi-100mm-hvitt),
  [outlet](https://www.bauhaus.is/nidurfallsstutur-100-75-hvitt),
  [bracket](https://www.bauhaus.is/rennuband-galv-jarn-100mm-hvitt-730059),
  [downpipe](https://www.bauhaus.is/nidurfallsror-o75mm-2-5m-dokkgratt),
  [bend](https://www.bauhaus.is/hne-fyrir-nidurfall-o75mm-45-hvitt),
  [A4 screws](https://www.bauhaus.is/pallaskrufa-o4-5x60mm-rydfri-a4-tx-nkt-250stk),
  [joist hanger](https://www.bauhaus.is/bjalkaskor-45x97mm-vormann-galv),
  [gravel](https://www.bauhaus.is/granit-mol-8-11mm-hvit-20kg-champost),
  [window](https://www.bauhaus.is/gluggi-toppstyrdur-550-x-550-mm-omedhondladur)
