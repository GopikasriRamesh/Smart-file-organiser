const vscode = require('vscode');
const { exec } = require('child_process');
const path = require('path');

function activate(context) {

    let disposable = vscode.commands.registerCommand(
        'file-organizer.organizeFiles',
        function () {

            if (!vscode.workspace.workspaceFolders) {
                vscode.window.showErrorMessage("Open a folder first!");
                return;
            }

            const folder = vscode.workspace.workspaceFolders[0].uri.fsPath;

            const scriptPath = path.join(__dirname, 'organiser', 'organiser.py');

            const command = `python "${scriptPath}" "${folder}"`;

            exec(command, (error, stdout, stderr) => {
                if (error) {
                    vscode.window.showErrorMessage(error.message);
                    return;
                }
                vscode.window.showInformationMessage("Files organized successfully!");
            });

        });

    context.subscriptions.push(disposable);
}

exports.activate = activate;
