import clipboardy from 'clipboardy';

let t = clipboardy.readSync()

t = t.replace(/ /g, "_")

clipboardy.writeSync(t)

