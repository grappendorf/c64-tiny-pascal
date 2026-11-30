program guess;
var secret, n, tries: integer;
begin
  secret := random mod 100 + 1;
  tries := 0;
  writeln('guess my number (1-100)');
  repeat
    write('your guess? ');
    readln(n);
    tries := tries + 1;
    if n < secret then
      writeln('too small');
    if n > secret then
      writeln('too big')
  until n = secret;
  write('yes! you needed ');
  writeln(tries, ' tries')
end.
