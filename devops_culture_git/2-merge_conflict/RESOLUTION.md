# Merge conflict resolution : 

I chose what was between the marks, version, with 1.1.0 on feature/scale-up and 2.0.0 on feature/dark-mode because it was that change between both branches.
I chose to keep 2.0.0 because there had an update to the dark-mode, so the versionning have to change.
The rest was not in conflict because just one of they branches changed the value of replica and feature_dark_mode. A conflict only arises if both branches change the same thing at the same line.
The smaller the change, the easier it is to fix if ther's a conflict.
