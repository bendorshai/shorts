(dir | grep -o -m 1 "[A-Za-z]*.sln") > temp.txt

FOR /F "tokens=* USEBACKQ" %%F IN (`cat temp.txt`) DO (
SET sln=%%F
)

rm temp.txt -f

IF /i "%sln%" == "" (
start code .
) else (
start %sln%
)

