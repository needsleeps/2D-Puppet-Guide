> บันทึกศึกษาเดิม (ภาษาอังกฤษ/ไทย) คัดลอกและตัดข้อมูลส่วนตัวออก ชื่อไฟล์ภาพ แผ่นเฟรม และโฟลเดอร์ที่กล่าวถึงไม่ได้รวมอยู่ในชุดนี้ ค่าต่างๆ เป็นค่าจาก ณ เวลาที่ศึกษา

# Body standard: human measure first, then anime style

Purpose: check proportions, real anatomy, joint movement and the physics of every pose; then stylise. Proportions need not be exact, but the figure must look complete, beautiful and dignified, and may be cute or goofy where it suits.

Scale: 168 cm = 7571 units, 45.07 units = 1 cm, floor 8110, crown 539.

## Lengths (share of height, Drillis and Contini averages, known from textbooks; not measured from clips)
| part | human | units | MiraZ rule |
|---|---|---|---|
| head | .130 | 984 | 1010, anime 7.5 heads |
| shoulder joint to elbow | .186 | 1408 | 85-95 % |
| elbow to wrist | .146 | 1105 | 85-95 % |
| hand | .108 | 817 | 75-90 %, small hands suit her |
| hip to knee | .245 | 1855 | 95-105 % |
| knee to ankle | .246 | 1862 | 100-110 %, long legs suit her |
Hanging arm: elbow at the waist (y 3340), wrist at the crotch (y 4324-4438), fingertip about mid thigh. Found in an earlier round: arms were 76-81 % and fingertips ended at the crotch in all twelve outfits. Now the wrist is at the crotch line in ten outfits, mint and noel a little above.

## Joint limits (degrees, active movement, healthy adult)
Arm sideways or forward 0-180, of which one third comes from the shoulder blade, so the shoulder rises above 30. Elbow bends 0-145, never backwards. Wrist 75 forward, 70 back, 20 to the thumb side, 35 to the little finger side. Forearm twist 80 each way. Neck turn 80, nod 45, tilt 45. Chest turn on the pelvis 35-40, side bend 30, forward bend 80. Hip lift 120, knee 135, ankle 20 up and 45 down, heel lift.

## Physics to calculate
- Balance: centre of mass over the feet (head 8 %, trunk 50, each arm 5, each leg 16). On one foot the pelvis moves over that foot (about 8-10 cm) before the other leaves the floor. Leaving balance is fine only for a fall, a stagger or a joke, and then the body has to answer.
- Gravity: 9.81 m/s2 = 44200 units/s2. Air time of a jump of h metres = 2*sqrt(2h/9.81): 10 cm .29 s, 20 cm .40 s, 30 cm .49 s. A crouch of .15-.25 s comes first, the landing sinks for .1-.2 s. Anime may hang up to 1.6 times longer.
- Pendulum: period = 2*pi*sqrt(L/g). A 60 cm lock swings in 1.3-1.6 s, 30 cm 1.0, a 10 cm ribbon end .6; cloth is slower because of the air. A hanging arm swings in about 1.5 s.
- Hands: everyday reach peaks at 1-2 m/s, lively 3-4, never over 5.5. Speed curve is a bell; the path is a slight arc (minimum jerk).
- Order: weight, hips, chest, shoulder, elbow, wrist, fingers; .05-.13 s between neighbours. Heavier parts start slower and stop later.
- A planted foot does not slide.

## Where anime leaves the human
Longer legs, small hands and feet, narrower waist, bigger head and eyes. Poses go past the human by line of action: one clear curve through head, chest, hips and foot; hips and shoulders tilt against each other (3-8 degrees); extremes held longer, transitions shorter; overshoot 5-15 %. For cute: knees and toes together, shoulders up, hands near the face, head tilt 8-14. For dignity: long neck, low shoulders, chest open, weight on one leg, slow start. For goofy: stretch and squash up to 15 %, pop between two extremes, asymmetric face. What must never go: a joint bent the wrong way, a limb that changes length in view for no reason, a hand that misses what it touches, a broken outline.

## Tools
node tools/body.cjs prop (lengths) ; node tools/body.cjs FILE.json (balance, joints, speed, jump, sliding feet for every act) ; node tools/joints.cjs OUT.jpg (joints and human lines over all outfits). PG=path selects the page.
