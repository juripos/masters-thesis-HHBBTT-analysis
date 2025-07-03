#!/bin/bash

#############################################################
# procedure: y
# check if exactly one argument is provided (which will be the discription of the new plots) y
# copy the folder from rivet_plots to rivet_plots_saved y
# rename it y
# save that new name y
# go to index html in old folder and copy line 49 bis 54 from index.html to tmp_fragment.html y
# store these lines and modify them: y
# insert \n in the beginning and at the end y
# remove <footer>\n y
# remove </footer>\n y
# infront of </pre></p> insert: "\n space space $1 \n" y
# replace all MY_HHBBTT_ANALYSIS with the new folder name y
# insert the new lines in front the 7th last line y
# (or maby 6th last, its in any case tested to be in the right place) y
#############################################################

#############################################################
# input:      $1 "Description of the new plots.\n  This part will apear in a new line."
#             $2 "Title that appears as link to the plot pages"
#
# output:     Plots will be copied and the input added to the index.html.
#             Also, index.html.bak is stored from the former version of index.html. (Could create a script that undoes the last saving process)
#             Lastly, a dummy file called saved.tmp is created such that one knows the current plots have been saved.
#############################################################


if [ "$#" -ne 2 ]; then
    echo "Error: Exactly two argument required!"
else
    echo "perfect: $1"
    echo "Title: $2"
    
    # Set base paths and date
    SRC_FOLDER="rivet_plots/MY_HHBBTT_ANALYSIS"
    DATE=$(date +%Y-%m-%d)
    DEST_BASE="rivet_plots_saved/MY_HHBBTT_ANALYSIS_${DATE}"
    DEST_FOLDER="$DEST_BASE"
    i=1

    # Check for existing folders and find a free name
    while [ -d "$DEST_FOLDER" ]; do
        DEST_FOLDER="${DEST_BASE}_$i"
        ((i++))
    done

    # Perform the copy
    cp -r "$SRC_FOLDER" "$DEST_FOLDER"
    echo "Copied to $DEST_FOLDER"

    # new folder name to be inserted in the index.html in rivet_plots_saved
    NEW_FOLDER_NAME="${DEST_FOLDER#rivet_plots_saved/}"
    echo "New folder name: $NEW_FOLDER_NAME"

    # store the respective content from the old index.html into a temporary file and modify it
    # sed -n '49,54p' rivet_plots/index.html > tmp_fragment.html
    tail -n 9 rivet_plots/index.html | head -n 6 > tmp_fragment.html
    # insert a new line in the beginning
    sed -i '1i\\' tmp_fragment.html
    # remove the footer commands
    sed -i '/<footer>/d' tmp_fragment.html
    sed -i '/<\/footer>/d' tmp_fragment.html
    # insert the provided description
    sed -i "s|<\/pre><\/p>|\n  $1\n</pre></p>|" tmp_fragment.html
    # replace the old name by the new name 
    sed -i "s|MY_HHBBTT_ANALYSIS|$NEW_FOLDER_NAME|g" tmp_fragment.html
    # replace the title that is displayed by the prvided one from the second input
    sed -i "s|${NEW_FOLDER_NAME}</a>|$2</a>|g" tmp_fragment.html
    # insert a small image that displays on the right
    sed -i "3i<a  href='$NEW_FOLDER_NAME/e_m_HH.pdf' ><img src='$NEW_FOLDER_NAME/e_m_HH.png' alt='e_m_HH' style='height:200px; float:right; margin-top:-55px; margin-left:15px;'/></a>" tmp_fragment.html
    # insert a description headline
    sed -i "7i</pre></p><p id="command">Description: <pre>" tmp_fragment.html

    # the new lines are diplayed in the standard output.
    cat tmp_fragment.html

    # Modify the "master" index.html: Backup the original file and copy the content
    cp rivet_plots_saved/index.html rivet_plots_saved/index.html.bak
    # Total number of lines in the file
    TOTAL_LINES=$(wc -l < rivet_plots_saved/index.html)
    # Line number to insert before (7th from the end)
    INSERT_BEFORE_LINE=$(( TOTAL_LINES - 5 ))
    # Compose the new file
    head -n $((INSERT_BEFORE_LINE - 1)) rivet_plots_saved/index.html > tmp_new_index.html
    cat tmp_fragment.html >> tmp_new_index.html
    tail -n +$((INSERT_BEFORE_LINE)) rivet_plots_saved/index.html >> tmp_new_index.html
    # Replace the original file with the modified one
    mv tmp_new_index.html rivet_plots_saved/index.html

    rm tmp_fragment.html

    # Add the same header and description also to the top of the webside where plots are displayed
    # The pattern "<h2>MY_HHBBTT_ANALYSIS</h2>" occurs exactly once, so this is unambiguous.
    sed -i "s|<h2>MY_HHBBTT_ANALYSIS</h2>|<h2>$2</h2>\n <p id=description>Description: <pre>\n  $1\n</pre></p>|" rivet_plots_saved/$NEW_FOLDER_NAME/index.html


    # create a dummy file that indicates the plos have been saved
    echo "Plots have been saved" > rivet_plots/saved.bak

fi
