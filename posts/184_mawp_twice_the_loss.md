# Eight Years Passes the Check Most People Run

Thursday 2026-12-17

![Eight Years Passes the Check Most People Run](../media/184_mawp_twice_the_loss.png)

A planner asks to move a thickness survey from 5 years to 8. The usual check says yes. The code's check says no.

The case: a DN 150 line, design pressure 6.0 MPa, thinnest reading 6.8 mm, corroding at 0.20 mm/yr. The next turnaround is 8 years out and nobody wants scaffolding in between.

The usual check projects the wall to the next inspection and asks if it still holds pressure. 8 years at 0.20 mm/yr leaves 5.20 mm, good for 8.53 MPa. Comfortable. Approved.

API 570 (4th Edition) asks for something harder in 7.5: "the wall thickness used in these computations shall be the actual thickness as determined by inspection minus twice the estimated corrosion loss before the date of the next inspection".

Twice. Run it again: 6.8 minus 3.2 leaves 3.60 mm, and the MAWP is 5.90 MPa against a 6.0 MPa design. The 8 year interval fails. At 5 years the doubled loss still leaves 4.80 mm and 7.87 MPa.

Why double? The rate is an estimate from a few readings, and the day you learn it was wrong is the next inspection. I read the factor of two as margin for a rate that turns out to be twice the estimate, for the whole interval.

It is also the half life rule in another form. This line needs 3.66 mm, so its remaining life is 15.7 years and half of that is 7.9. With a formula that is linear in thickness, both checks give the same limit. If an interval passes one and fails the other, an input differs between them.

What this does not cover: the structural minimum thickness, which can govern on small lines, and local damage a spot reading never saw.

On Monday, take the last three interval extensions your site approved and rerun them with twice the loss.

How does your program check an extension: projected wall, half life, or MAWP at the next inspection?

## Requirements quoted

> "the wall thickness used in these computations shall be the actual thickness as determined by inspection minus twice the estimated corrosion loss before the date of the next inspection"
>
> API 570, 7.5

## Note

The code on the image runs as shown, with synthetic inputs: 168.3 mm OD, seamless pipe and an assumed allowable stress of 138 MPa. Use the value for your own material and temperature. MAWP uses 2SEt/D, the form in the worked examples of API 570 Annex D (4th Edition, 2016).
