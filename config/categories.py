# cd C:\AppDevelopment\TimeTamer
# python -m venv .venv
# .venv\Scripts\activate

web_categories = {
    # Content Creation & Media
    'Content Creation': {
        'quip'              : ['quip', 'quip-amazon', 'quip -', ' - quip'],
        'rise'              : ['rise 360'],
        'merlon'            : ['merlon'],
        'isengard'          : ['isengard'],
        'bottlenose'        : ['bottlenose'],
        'carbon'            : ['carbon'],
        'adobe stock'       : ['adobe stock'],
        'taskei'            : ['taskei'],
        'design inspector'  : ['design-inspector', 'design inspector']
    },

    # Collaboration Tools
    'Communication': {
        'slack'             : ['slack.com'],
        'workdocs'          : ['workdocs'],
        'gather'            : ['gather.a2z', 'amazon gather'],
        'livestream'        : ['livestream'],
        'microsoft teams'   : ['microsoft teams', 'teams.microsoft.com', 'teams'],
        'zoom'              : ['zoom.us', 'zoom'],
        'linkedin'          : ['linkedin.com', 'linkedin'],
        'messenger'         : ['messenger.com', 'messenger'],
        'discord'           : ['discord.com', 'discord'],
        'facebook'          : ['facebook']
    },
    
    # Time Tracking Tools
    'Project Management': {
        'clarizen'          : ['clarizen.com'],
        'asana'             : ['asana']
    },

    # AI Usage
    'AI Usage': {
        'content workbench' : ['content workbench', 'forge', 'forge workbench', 'workbench'],
        'cedric'            : ['cedric'],
        'anthropic'         : ['anthropic'],
        'chat gpt'          : ['chat gpt']
    },

    # HR & Employee Services
    'HR & IT': {
        'a to z'            : ['a to z', 'atoz', 'amazon a to z'],
        'adp'               : ['adp'],
        'concur'            : ['concur'],
        'embark'            : ['embark'],
        'culture cloud'     : ['culturecloud'],
        'smart forms'       : ['smart forms'],
        'it portal'         : ['it portal'],
    },
    
    # Documentation & Knowledge Base
    'Documentation Review': {
        'wiki'              : ['wiki', 'xwiki'],
        'aws style guide'   : ['aws style guide'],
        'aws documentation' : ['docs.aws', 'docs']
    },
    
    # Learning & Development
    'Learning & Development': {
        'skill builder'     : ['skill builder', 'aws skill builder', 'skillbuilder.aws', 'course player', 'aws certification', 'aws certification -', '- aws certification', 'exam guide', 'get aws certified', 'learning library', 'learninglibrary', 'aws.training'],
        'certmetrics'       : ['certmetrics'],
        'forte'             : ['forte'],
        'udemy'             : ['udemy', '| udemy', 'udemy |', 'udemy.com', 'online courses'],
        'coursera'          : ['coursera', 'coursera |', '| coursera']
    },

    # Data Analytics
    'Data Analytics': {
        'kingpin'           : ['kingpin'],
        'spyglass'          : ['spyglass'],
        'torta'             : ['torta', 'project torta'],
        'field sense'       : ['field sense', 'field-sense', 'fieldsense'],
        'quicksight'        : ['quicksight'],
        'dev tools'         : ['devtools']
    },
    
    # External Research
    'External Research': {
        'youtube'           : ['youtube.com', ' - youtube'],
        'google search'     : ['google search', 'search - google'],
        'google drive'      : ['google drive']
    },

    # Miscellaneous
    'Miscellaneous': {
        'recent downloads'  : ['recent download history'],
        'landing page'      : ['new tab', 'home', 'open'],
        'untitled page'     : ['untitled page', 'untitled pages'],
        'login'             : ['sign in', 'login', 'log in', 'signin'],
        'error page'        : ['error page', 'session error'],
        'file upload'       : ['file upload']
    }
}

app_categories = {
    # Content Creation
    'Content Creation': {
        'word'              : ['winword.exe', 'word.exe'],
        'powerpoint'        : ['powerpnt.exe'],
        'notepad'           : ['notepad.exe', 'notepad++.exe'],
        'wordpad'           : ['wordpad.exe'],
        'ppt-to-video'      : ['lev_ppt_to_video']
    },

    # Productivity & Data Processing
    'Data Processing': {
        'excel'             : ['excel.exe'],
        'calc'              : ['calc.exe'],
        'calculator'        : ['calculator.exe']
    },
    
    # Communication & Collaboration
    'Communication': {
        'outlook'           : ['outlook.exe'],
        'teams'             : ['teams.exe'],
        'slack'             : ['slack.exe'],
        'chime'             : ['chime.exe'],
        'zoom'              : ['zoom.exe'],
        'discord'           : ['discord.exe']
    },
    
    # Coding and Automation Tools
    'Coding & Automation': {
        'vscode'            : ['code.exe'],
        'visual studio'     : ['devenv.exe'],
        'powershell'        : ['powershell.exe'],
        'python'            : ['python.exe'],
        'command prompt'    : ['cmd.exe'],
        'git'               : ['git.exe', 'githubdesktop.exe'],
        'terminal'          : ['windowsterminal.exe']
    },
    
    # Media Production
    'Media Production': {
        'audacity'          : ['audacity.exe'],
        'camtasia'          : ['camtasia.exe', 'camtasiastudio.exe'],
        'obs'               : ['obs.exe', 'obs64.exe'],
        'snagit'            : ['snagitcapture.exe', 'snagiteditor.exe', 'snagit.exe'],
        'photos'            : ['photos.exe'],
        'color analyzer'    : ['colour contrast analyser.exe'],
        'adobe reader'      : ['acrobat.exe', 'acrord32.exe'],
        'paint'             : ['mspaint.exe'],
        'photoshop'         : ['photoshop.exe']
    },

    # System & Utilities
    'System Tools': {
        'file explorer'     : ['explorer.exe'],
        'task manager'      : ['taskmgr.exe'],
        'settings'          : ['systemsettings.exe'],
        'control panel'     : ['control.exe'],
        'registry editor'   : ['regedit.exe']
    },

    # Browsers
    'Web': {
        'chrome'            : ['chrome.exe'],
        'edge'              : ['msedge.exe'],
        'firefox'           : ['firefox.exe'],
        'opera'             : ['opera.exe'],
        'safari'            : ['safari.exe']
    }
}