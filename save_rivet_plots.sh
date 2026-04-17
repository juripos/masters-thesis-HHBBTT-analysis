#!/bin/bash

#############################################################
# input:      -d: destination folder name (for inside the ./rivet_plots_latex/ folder). Usefull for updating plots in the tex document
#                 disclaimer: this option requires an argument, but also acts as switch meaning the plots are then ONLY stored to the latex folder. 
#             -u: update: takes a string of (several space separated) histo names, that should be updated in an EXISTING folder inside the latex folder.
#                 e.g.: "e_HT_Jets e_m_HH e_dR_b2tau2"
#             $1: "Description of the new plots.\n  This part will apear in a new line."
#             $2: "Title that appears as link to the plot pages"
#
# output:     Plots will be copied and the input added to the index.html.
#             Also, index.html.bak is stored from the former version of index.html. (Could create a script that undoes the last saving process)
#             Lastly, a dummy file called saved.tmp is created such that one knows the current plots have been saved.
#############################################################

### Inputs handling: #######################################################################
PositionCount=0
# unsetting all option arguments, for being able to use default values instead
unset d
unset u
while getopts ":d:u:" opt; do
    case $opt in
        # 'd:' in the string above tells that d takes an option argument
        d)
            echo "-d was triggered, Parameter: $OPTARG" >&2
            d="$OPTARG"
            ((++PositionCount))  # needs to be increased by 1 for the argument
            ;;
        u)
            echo "-u was triggered, Parameter: $OPTARG" >&2
            u="$OPTARG"
            ((++PositionCount))  # needs to be increased by 1 for the argument
            ;;
        # examples for options without an argument (flag / switch)
        # x)
        #     echo "-x was triggered" >&2
        #     ;;
        # y)
        #     echo "-y was triggered" >&2
        #     ;;
        \?)
            echo "Invalid option: -$OPTARG" >&2
            exit 1
            ;;
        # checks if there is an argument following for options with ":"
        :)
            echo "Option -$OPTARG requires an argument." >&2
            exit 1
            ;;
    esac

    # checks if the argument is valid i.e. not starting with "-"
    case "$OPTARG" in
        -*) echo "Option $opt needs a valid argument, but got $OPTARG"
        exit 1
        ;;
    esac
    ((++PositionCount))
done
# shift the positional arguments by the number of options + option arguments
shift $PositionCount
echo done processing arguments: d=${d:-none} u=${u:-none} positional args = $@
############################################################################################

# echo number of inuputs $#
# exit 1


if [ "$#" -ne 2 ]; then
    echo "Error: Exactly two argument required!"
    exit 1
fi

# if the destination folder is not specified, save to rivet_plots_saved
if [ -z $d ]; then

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

# if the destination folder is specified, save to the latex folder
else

    echo 
    echo "----- Saving also to LaTeX folder --------------------------------------"
    echo Name: $d
    
    # Set base paths and date
    SRC_FOLDER="rivet_plots/MY_HHBBTT_ANALYSIS"
    DEST_BASE="rivet_plots_latex"
    DEST_FOLDER="${DEST_BASE}/${d}"

    store_to_dir() {
        # args: $1, $2, destination, predest
        local DEST="$3"
        local PREDEST="$4"

        echo Inside store_to_dir: "1 = $1, 2 = $2, 3 = $3, 4 = $4"

        # check if the desired target directory contains a subdir
        if [ ${DEST#*/} != $DEST ]; then
            # check if the subdir exists already, and create it if not
            if [ ! -d "${DEST_BASE}/${PREDEST}${DEST%%/*}" ]; then
                echo
                echo Destination folder did not exist.
                echo Createing it...
                echo mkdir ${DEST_BASE}/${PREDEST}${DEST%%/*}
                echo 

                # create it and place a new index.html inside it, as well as a default.mplstyle
                mkdir ${DEST_BASE}/${PREDEST}${DEST%%/*}
                cp "rivet_plots_latex/base_index.html" "${DEST_BASE}/${PREDEST}${DEST%%/*}/index.html"
                cp "rivet_plots_latex/default.mplstyle" "${DEST_BASE}/${PREDEST}${DEST%%/*}/default.mplstyle"
                sed -i "s|<h1>Plots from Rivet analyses</h1>|<h2>Plots/${PREDEST}${DEST%%/*}</h2>|" "${DEST_BASE}/${PREDEST}${DEST%%/*}/index.html"

                # create the html fragmet that should be inserted in the "current" folders index.html
                echo "<h2><a href=\"${DEST%%/*}/index.html\" style=\"text-decoration:none;\">${DEST%%/*}</a></h2>" > tmp_fragment.html
                sed -i '1i\\' tmp_fragment.html
                cat tmp_fragment.html

                # Modify the index.html: Backup the original file and copy the content
                cp ${DEST_BASE}/${PREDEST}index.html ${DEST_BASE}/${PREDEST}index.html.bak
                # Total number of lines in the file
                TOTAL_LINES=$(wc -l < "${DEST_BASE}/${PREDEST}index.html")
                # Line number to insert before (7th from the end)
                INSERT_BEFORE_LINE=$(( TOTAL_LINES - 5 ))
                # Compose the new file
                head -n $((INSERT_BEFORE_LINE - 1)) "${DEST_BASE}/${PREDEST}index.html" > tmp_new_index.html
                cat tmp_fragment.html >> tmp_new_index.html
                tail -n +$((INSERT_BEFORE_LINE)) "${DEST_BASE}/${PREDEST}index.html" >> tmp_new_index.html
                # Replace the original file with the modified one
                mv tmp_new_index.html "${DEST_BASE}/${PREDEST}index.html"

                rm tmp_fragment.html
            fi

            store_to_dir "$1" "$2" "${DEST#*/}" "${PREDEST}${DEST%%/*}/"

        # Last recusion, where no subfolder is left
        else

            # Perform the copy
            cp -r "$SRC_FOLDER" "$DEST_FOLDER"
            echo "Copied to $DEST_FOLDER"

            # new folder name to be inserted in the index.html in rivet_plots_latex
            NEW_FOLDER_NAME="${DEST_FOLDER##*/}"
            echo "New folder name: $NEW_FOLDER_NAME"

            # create the html fragmet that should be inserted in the "current" folders index.html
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

            # Modify the index.html: Backup the original file and copy the content
            cp ${DEST_BASE}/${PREDEST}index.html ${DEST_BASE}/${PREDEST}index.html.bak
            # Total number of lines in the file
            TOTAL_LINES=$(wc -l < ${DEST_BASE}/${PREDEST}index.html)
            # Line number to insert before (7th from the end)
            INSERT_BEFORE_LINE=$(( TOTAL_LINES - 5 ))
            # Compose the new file
            head -n $((INSERT_BEFORE_LINE - 1)) ${DEST_BASE}/${PREDEST}index.html > tmp_new_index.html
            cat tmp_fragment.html >> tmp_new_index.html
            tail -n +$((INSERT_BEFORE_LINE)) ${DEST_BASE}/${PREDEST}index.html >> tmp_new_index.html
            # Replace the original file with the modified one
            mv tmp_new_index.html ${DEST_BASE}/${PREDEST}index.html

            rm tmp_fragment.html

            # Add the same header and description also to the top of the webside where plots are displayed
            # The pattern "<h2>MY_HHBBTT_ANALYSIS</h2>" occurs exactly once, so this is unambiguous.
            sed -i "s|<h2>MY_HHBBTT_ANALYSIS</h2>|<h2>Plots/${PREDEST} $2</h2>\n<p id=description>Description: <pre>\n  $1\n</pre></p>|" ${DEST_BASE}/${PREDEST}$NEW_FOLDER_NAME/index.html


            # create a dummy file that indicates the plos have been saved to the latex export folder
            echo "Plots have been saved to the latex export folder" > rivet_plots/saved_tex.bak

        fi
    }


    # Check if the folder exists, and ask if it should be overwritten
    if [ -d "$DEST_FOLDER" ]; then
        read -p "The folder ${DEST_FOLDER} exists, overwrite? (y/n): " -n 1 -r
        echo ""
        if [[ $REPLY =~ ^[Yy]$ ]]; then
            echo Coninuing...
            echo Overwriting with new version of plots
            echo
            # Perform the copy
            if [ -n "$u" ]; then
                for v in $u; do
                    cp "$SRC_FOLDER/${v}__data.py" "$DEST_FOLDER"
                    cp "$SRC_FOLDER/${v}.pdf" "$DEST_FOLDER"
                    cp "$SRC_FOLDER/${v}.png" "$DEST_FOLDER"
                    cp "$SRC_FOLDER/${v}.py" "$DEST_FOLDER"
                done
                echo copied in loop: cp "$SRC_FOLDER/{$u}{,__data}.* $DEST_FOLDER"
                echo Copied to $DEST_FOLDER
            else
                rm -rf "$DEST_FOLDER"
                cp -r "$SRC_FOLDER" "$DEST_FOLDER"
                echo "cp -r" "$SRC_FOLDER" "$DEST_FOLDER"
                echo "Copied to $DEST_FOLDER"
            fi

            NEW_FOLDER_NAME="${DEST_FOLDER##*/}"
            PREDEST=${d%/*}/

            # When overwriting the folder, also description and title should be edited
            sed -i "s|<h2><a href=\"$NEW_FOLDER_NAME/index.html\" style=\"text-decoration:none;\">.*</a></h2>|<h2><a href=\"$NEW_FOLDER_NAME/index.html\" style=\"text-decoration:none;\">$2</a></h2>|" ${DEST_BASE}/${PREDEST}index.html
            DESCRIPTION_START=$(awk "/<h2><a href=\"$NEW_FOLDER_NAME\/index.html\"/ {found=1} found && /id=command>Description: <pre>/ {print NR; exit}" ${DEST_BASE}/${PREDEST}index.html)
            DESCRIPTION_END=$(awk "/<h2><a href=\"$NEW_FOLDER_NAME\/index.html\"/ {found=1} found && /id=command>Description: <pre>/ {found1=1} found1 && /<\/pre><\/p>/ { ++c; if(c==2) {print NR; exit}}" ${DEST_BASE}/${PREDEST}index.html)
            echo $DESCRIPTION_START ___ $DESCRIPTION_END
            sed -i "${DESCRIPTION_START},${DESCRIPTION_END}c\</pre></p><p id=command>Description: <pre>\n  $1\n</pre></p>" ${DEST_BASE}/${PREDEST}index.html

            # Add the same header and description also to the top of the webside where plots are displayed
            # The pattern "<h2>MY_HHBBTT_ANALYSIS</h2>" occurs exactly once, so this is unambiguous.
            sed -i "s|<h2>MY_HHBBTT_ANALYSIS</h2>|<h2>Plots/${PREDEST}${NEW_FOLDER_NAME}: $2</h2>\n<p id=description>Description: <pre>\n  $1\n</pre></p>|" ${DEST_BASE}/${PREDEST}$NEW_FOLDER_NAME/index.html

            # create a dummy file that indicates the plos have been saved to the latex export folder
            echo "Plots have been saved to the latex export folder" > rivet_plots/saved_tex.bak
        else
            echo Abborting to overwrite
            exit 0
        fi
    else
        if [ -n "$u" ]; then
            echo "Error: you tried to overwrite specific files ($u) in a non-existing destination $d"
            exit 1
        fi
        store_to_dir "$1" "$2" "$d" ""
    fi


fi
