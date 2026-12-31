# Grabbing parts of a 2D puppet

- Decide the zone from landmarks of the REST drawing (mesh rest coordinates), never from screen position, so a raised arm keeps its labels. Paint a zone map and look at it.
- Zones worth separating: knee, thigh, lower belly, belly, chest, upper chest, neck, shoulder, upper arm, elbow, forearm, each finger; earlier cheek, head, hand, leg. A first map with one block "body" of 508 cells was too coarse. MiraZ now has 43-47 zones standing, 35-39 seated. Write this list first, draw the map, count the names, then program reactions.
- Pick in reverse drawing order: what lies in front answers first; back hair and tail last.
- Start the grip gently (weight .2 rising to 1 in about .25 s), and limit the change of the TARGET angle per frame from the last target. Limiting it from the current pose makes the limb crawl.
- Arm: two-bone reach with the elbow kept low; open the palm when one finger is touched, so it can be seen.
- Cheek: move skin, the lock over it, and the layer under the locks with the same field. From the contact height down a lock moves as a whole, or it folds over its own edge.
- Hair and cloth drawn as one sheet with several chains: a pull must take the neighbours along. Slope of the pull field = .86 x pull / width; keep it under .4 or the sheet is crushed, above 1 it folds and shows a cut edge. Exclude the lock of the other side.
- Long skirt: damp the vertical pull strongly, a lifted hem looks torn.
- Seated: press on the body wins over other uses of the mouse; the hand returns to the place it was wanted at.
- Test: every zone held, dragged at random and released; numbers sound, no joint jump over 15 degrees a frame, all home after 6 s; then real touch events with one and two fingers; then enlarged frames at start, hold and release.
