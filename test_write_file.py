from fs_tools import write_file

result = write_file(
    "output/summary.txt",
    "This is my first generated resume summary."
)

print(result)