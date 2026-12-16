-- Make tables look the way they do on GitHub.
-- * Columns with no explicit alignment are left-aligned (Typst would
--   centre them).
-- * Column widths are left to the renderer. Pandoc otherwise derives them
--   from the length of the |---| separators, which squeezes some columns
--   until their text overflows.
function Table(tbl)
  for i, spec in ipairs(tbl.colspecs) do
    local align = spec[1]
    if align == pandoc.AlignDefault then
      align = pandoc.AlignLeft
    end
    tbl.colspecs[i] = {align, pandoc.ColWidthDefault}
  end
  return tbl
end
