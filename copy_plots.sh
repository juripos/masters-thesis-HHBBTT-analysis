#!/bin/bash

#############################################################
# procedure: y
# check if exactly one argument is provided (which will be the discription of the new plots) y
# copy the folder from rivet-plots to rivet-plots-saved y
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


if [ "$#" -ne 1 ]; then
    echo "Error: Exactly one argument required!"
else
    echo "perfect: $1"
    
    # Set base paths and date
    SRC_FOLDER="rivet-plots/MY_HHBBTT_ANALYSIS"
    DATE=$(date +%Y-%m-%d)
    DEST_BASE="rivet-plots-saved/MY_HHBBTT_ANALYSIS_${DATE}"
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

    NEW_FOLDER_NAME="${DEST_FOLDER#rivet-plots-saved/}"
    echo "New folder name: $NEW_FOLDER_NAME"

    # store the respective content from the old index.html into a temporary file and modify it
    sed -n '49,54p' rivet-plots/index.html > tmp_fragment.html
    # insert a new line in the beginning
    sed -i '1i\\' tmp_fragment.html
    # remove the footer commands
    sed -i '/<footer>/d' tmp_fragment.html
    sed -i '/<\/footer>/d' tmp_fragment.html
    # insert the provided description
    sed -i "s|<\/pre><\/p>|\n  $1\n</pre></p>|" tmp_fragment.html
    # replace the old name by the new name 
    sed -i "s/MY_HHBBTT_ANALYSIS/$NEW_FOLDER_NAME/g" tmp_fragment.html

    cat tmp_fragment.html

    # Modify the "master" index.html: Backup the original file and copy the content
    cp rivet-plots-saved/index.html rivet-plots-saved/index.html.bak
    # Total number of lines in the file
    TOTAL_LINES=$(wc -l < rivet-plots-saved/index.html)
    # Line number to insert before (7th from the end)
    INSERT_BEFORE_LINE=$(( TOTAL_LINES - 5 ))
    # Compose the new file
    head -n $((INSERT_BEFORE_LINE - 1)) rivet-plots-saved/index.html > tmp_new_index.html
    cat tmp_fragment.html >> tmp_new_index.html
    tail -n +$((INSERT_BEFORE_LINE)) rivet-plots-saved/index.html >> tmp_new_index.html
    # Replace the original file with the modified one
    mv tmp_new_index.html rivet-plots-saved/index.html

    rm tmp_fragment.html

fi
