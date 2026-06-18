# .bashrc

# Source global definitions
if [ -f /etc/bashrc ]; then
	. /etc/bashrc
fi

# User specific environment
if ! [[ "$PATH" =~ "$HOME/.local/bin:$HOME/bin:" ]]
then
    PATH="$HOME/.local/bin:$HOME/bin:$PATH"
fi
export PATH

# Uncomment the following line if you don't like systemctl's auto-paging feature:
# export SYSTEMD_PAGER=

# User specific aliases and functions
if [ -d ~/.bashrc.d ]; then
	for rc in ~/.bashrc.d/*; do
		if [ -f "$rc" ]; then
			. "$rc"
		fi
	done
fi

unset rc

############## ATLAS Software imports and custom aliases: ########################################
setupATLAS ()
{ 
    if [ -d /cvmfs/atlas.cern.ch/repo/ATLASLocalRootBase ]; then
        export ALRB_localConfigDir="/etc/hepix/sh/GROUP/zp/alrb";
        export ATLAS_LOCAL_ROOT_BASE=/cvmfs/atlas.cern.ch/repo/ATLASLocalRootBase;
        source $ATLAS_LOCAL_ROOT_BASE/user/atlasLocalSetup.sh;
        return $?;
    else
        \echo "Error: cvmfs/atlas.cern.ch/repo/ATLASLocalRootBase is unavailable" 1>&2;
        return 64;
    fi
}

# alias setup_rthena=". ~/setup_rthena.sh"
alias setup_rthena410=". /home/fr/fr_jp342/setup_rthena4.1.0.sh"
# alias setup_rivet410=". ~/setup_rivet4.1.0.sh"
export RUCIO_ACCOUNT="jpospiec"
export work14="/work/classic/fr_jp342-event_generation/14TeV/hh_mc_gghh/"
export COLORS=("#3f90da" "#ffa90d" "#bc1e00" "#94a4a2" "#832db5" "#a96b59" "#e76300" "#b8ab6f" "#707480" "#92dadd")
