import clipboardy from 'clipboardy';
import child_process from 'child_process';

let number = undefined;

if (process.argv.length > 2) { 
    number = process.argv[2];
} else {
    number = clipboardy.readSync()
}

let formattedNumber = number.replace(/-/g, "").replace(/ /g, "")

if (formattedNumber.startsWith("0")) { 
    formattedNumber = "972" + formattedNumber.slice(1)
}

if (!formattedNumber) { 
    throw "failed to process phone number"
}

child_process.exec(`start chrome https://wa.me/${formattedNumber}`,
    function (error, stdout, stderr) {
        if (error !== null) {
             console.log('exec error: ' + error);
        }
    });
