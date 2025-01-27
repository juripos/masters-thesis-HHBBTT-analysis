#!/bin/bash

# Check if arguments are provided
# if [ "$#" -lt 2 ]; then
#     echo "Usage: $0 <old_folder_path> <new_folder_path>"
#     exit 1
# fi

# Variables
OLD_FOLDER="rivet-plots"
NEW_FOLDER="rivet-output"
DATE=$(date +%Y-%m-%d)  # Format: 'YYYY-MM-DD'
APPENDIX=$1 # optional
if [[ -n "$APPENDIX" ]]; then
    NEW_ANALYSIS_FOLDER="MY_HHBBTT_ANALYSIS_${DATE}_${APPENDIX}"
else
    NEW_ANALYSIS_FOLDER="MY_HHBBTT_ANALYSIS_${DATE}"
fi

echo $NEW_ANALYSIS_FOLDER

# # Create the new folder if it doesn't exist
# mkdir -p "$NEW_FOLDER"

# # Copy content excluding index.html
# rsync -av --exclude="index.html" "$OLD_FOLDER/" "$NEW_FOLDER/"

# # Rename "MY_ANALYSIS" folder inside the new folder
# if [ -d "$NEW_FOLDER/MY_ANALYSIS" ]; then
#     mv "$NEW_FOLDER/MY_ANALYSIS" "$NEW_FOLDER/$NEW_ANALYSIS_FOLDER"
# else
#     echo "MY_ANALYSIS folder not found in $NEW_FOLDER."
# fi

# # Modify and save the new index file
# if [ -f "$OLD_FOLDER/index.html" ]; then
#     sed "s/MY_ANALYSIS/$NEW_ANALYSIS_FOLDER/g" "$OLD_FOLDER/index.html" > "$NEW_FOLDER/index_2.html"
# else
#     echo "index.html not found in $OLD_FOLDER."
# fi

# echo "Task completed!"