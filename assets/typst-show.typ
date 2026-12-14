// Allow long tables (inside figures) to break across pages instead of
// overflowing and overprinting at the bottom of a page.
#show figure.where(kind: "quarto-float-tbl"): set block(breakable: true)
#show figure.where(kind: table): set block(breakable: true)

// Keep header rows repeating and rows intact when a table spans pages.
#show table: set block(breakable: true)
#set table(stroke: (x, y) => if y == 0 { (bottom: 0.7pt) } else { (bottom: 0.25pt + luma(200)) })
#show table.cell.where(y: 0): set text(weight: "bold")
#show table.cell: set par(justify: false)
#set table(align: left + top, inset: (x: 5pt, y: 4pt))
