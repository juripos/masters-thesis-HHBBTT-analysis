import sys

print("The given sys.argv[1] is: ", sys.argv[1])

with open("MY_HHBBTT_ANALYSIS_layout.plot") as f:
    content = f.read()
    content = content.replace("ARGUMENT1",sys.argv[1])
    # print(content)
    with open("MY_HHBBTT_ANALYSIS.plot", "w") as o:
        o.write(content)
