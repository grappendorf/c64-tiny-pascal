(* the famous one-line maze *)
(* stop it with run/stop    *)
program maze;
begin
  repeat
    write(chr(205 + random mod 2))
  until 1 = 2
end.
