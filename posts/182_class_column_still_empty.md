# Eight Lines Extracted. The Class Column Is Still Empty.

Tuesday 2026-12-15

![Eight Lines Extracted. The Class Column Is Still Empty.](../media/182_class_column_still_empty.png)

Can you assign a piping class from the P&ID alone? For half the lines on this sheet, no.

A common case: a unit with 1,400 line numbers and a deadline to load them into the inspection database, each with a class. The usual move is to sort by service name and fill down. "Off gas" becomes Class 2 because fuel gas is Class 2. Done by Friday.

The image is an invented overhead system I use to test my P&ID extraction. The drawing goes in. The line list, the circuits and a first CML proposal come out: eight line numbers, seven circuits, twelve CMLs. The class column I leave empty on purpose, because the drawing does not hold what the class depends on.

Take the 4 inch sour off gas line. API 570 (4th Edition) 6.3.4.2 lists as a Class 1 example: "Hydrogen sulfide (greater than 3 % weight) in a gaseous stream." At 2 % by weight, with nothing else pushing it up, this line is Class 2, with a 10 year ceiling on thickness readings. At 5 % it is Class 1, with 5. The P&ID says "sour gas" either way. The answer is in a lab result.

Same for the naphtha lines: their class turns on operating temperature against flash point and boiling point. And for any line it turns on the route. Piping over or adjacent to water, or over a public throughway, is on the Class 1 list too.

So the split I would defend: the extraction does the typing and keeps every sheet consistent. The engineer fills three more columns before a class is accepted: operating temperature, flash and boiling point of the stream, H2S content. Plus one walk of the route.

On Monday, pick 20 lines from your database and ask where each class came from. If the answer is "the service description", you have a list to rework.

Which input is hardest to get when you classify a line?

## Requirements quoted

> "Hydrogen sulfide (greater than 3 % weight) in a gaseous stream."
>
> API 570, 6.3.4.2

## Note

The sheet is invented for illustration: no real plant, tags or data. Class examples are in API 570, 4th Edition (2016), 6.3.4.2 to 6.3.4.5, and the interval ceilings per class in 6.3.3.
