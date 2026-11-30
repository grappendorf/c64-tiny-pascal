program stars;
var i, j: integer;

procedure row;
begin
  for j := 1 to i do write('*');
  writeln
end;

begin
  for i := 1 to 10 do row;
  i := 9;
  while i > 0 do
  begin
    row;
    i := i - 1
  end
end.
