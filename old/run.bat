@ECHO OFF

dir c:\code | grep -o "[ ][a-z-]*%2[a-z-]*" > temp.txt

FOR /F "tokens=* USEBACKQ" %%F IN (`cat temp.txt`) DO (
SET proj=%%F
)

rm temp.txt -f

cmd /k "cd c:\code\%proj% & %1"