import clipboardy from 'clipboardy';
let data = "";
if (process.argv.length > 2) { 
    data = process.argv[2];
}
let x = clipboardy.readSync(data);
clipboardy.writeSync(x.toUpperCase());