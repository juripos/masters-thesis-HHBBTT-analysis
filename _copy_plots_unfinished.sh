#!/bin/bash

#############################################################
# procedure:
# copy the folder from rivet-plots to rivet-plots-saved and rename it
# save that new name
# go to index html in old folder and copy line 49 bis 54 from index.html
# store these lines and modify them:
# insert \n in the beginning and at the end
# remove <footer>\n
# remove </footer>\n
# infront of </pre></p> insert:
<<'COMMENT1'
\n space space COMMENT ON THE STORED PLOTS
\n space space OVER SEVERAL LINES \n
COMMENT1
# replace all MY_HHBBTT_ANALYSIS with the new folder name
# insert the new lines in front of:
<<'COMMENT'
<p></p>
<footer>
</footer>
COMMENT
#############################################################
