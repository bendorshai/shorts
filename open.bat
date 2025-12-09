@echo off

cd c:\code

(dir c:\code | grep -o -m 1 " [ ][a-z-]*%1[a-z-]*") > temp.txt

FOR /F "tokens=* USEBACKQ" %%F IN (`cat temp.txt`) DO (
SET proj=%%F
)

rm temp.txt -f

IF [%2]==[] (
	explorer c:\code\%proj%
) else (
	cd c:\code\%proj%
	%2 %3 %4 %5 %6 %7 %8 %9
)

