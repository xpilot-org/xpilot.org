#!/bin/sh

if test "$USER" == "bjorn" ; then
	USER=bjoerns
fi
echo "Syncing htdocs with www.xpilot.org using SourceForge user ${USER}"

/usr/bin/rsync -ariRvP -e ssh \
	htdocs			\
	${USER},xpilotgame@web.sourceforge.net:

# --delete
