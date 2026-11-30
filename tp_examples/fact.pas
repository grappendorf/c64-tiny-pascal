program fact;
var i, n, f: integer;

procedure line;
begin
  writeln('--------------------')
end;

begin
  line;
  write('how many (1-7)? ');
  readln(n);
  f := 1;
  for i := 1 to n do
  begin
    f := f * i;
    writeln(i, '! = ', f)
  end;
  line
end.
