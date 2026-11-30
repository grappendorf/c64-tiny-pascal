program primes;
var n, d, p: integer;
begin
  writeln('primes up to 200:');
  for n := 2 to 200 do
  begin
    p := 1;
    d := 2;
    while (d * d <= n) and (p = 1) do
    begin
      if n mod d = 0 then p := 0;
      d := d + 1
    end;
    if p = 1 then write(n, ' ')
  end;
  writeln
end.
