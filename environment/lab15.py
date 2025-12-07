import os
import subprocess

# Exercise 1: Run Bash 'ls' using os.system
os.system("ls")

# Exercise 2: Run 'ls' using subprocess.run
subprocess.run(["ls"])

# Exercise 3: Run 'ls -l' (long listing)
subprocess.run(["ls", "-l"])

# Exercise 4: Run 'ls -l README.md' (file details)
subprocess.run(["ls", "-l", "README.md"])

# Exercise 5: Run 'uname -a' to get system info
command = "uname"
commandArgument = "-a"
print(f'Gathering system information with command: {command} {commandArgument}')
subprocess.run([command, commandArgument])

# Exercise 6: Run 'ps -x' to list active processes
command = "ps"
commandArgument = "-x"
print(f'Gathering active process information with command: {command} {commandArgument}')
subprocess.run([command, commandArgument])
