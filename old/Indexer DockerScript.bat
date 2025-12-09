echo "start the docker VM"
docker-machine start default

echo "set docker enviorment variables, like IP"
FOR /f "tokens=*" %%i IN ('docker-machine env default --shell cmd') DO %%i

echo "set debug information"
cd C:\Code\kela-radark-indexer\RadarkIndexer\bin\debug
..\..\..\packages\Mono.pdb2mdb.0.1.0.20130128\tools\pdb2mdb.exe RadarkIndexer.exe

echo "Build a Docker container (image) from a dockerfile"
docker build -t radarkindexer .

echo "expose the port 12345 for debugging, run the cmd command inside dockerfile"
docker run -i -t -p 12345:12345 radarkindexer
pause