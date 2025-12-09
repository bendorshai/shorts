docker-machine start default
FOR /f "tokens=*" %%i IN ('docker-machine env default --shell cmd') DO %%i
cmd