from config.categories import app_categories, web_categories

# Uncomment the print statements for debugging.

# cd C:\AppDevelopment\TimeTamer
# python -m venv .venv
# .venv\Scripts\activate

class CategoryManager:
    def __init__(self):
        self.app_categories = app_categories
        self.web_categories = web_categories

    # Determine the category of a window based on its title and process name
    def get_website_category(self, window_title, process_name):
        window_lower = window_title.lower()
        process_lower = process_name.lower()
        
        # First, check web categories based on window title
        # print(f"Categorizing - Title: {window_title}, Process: {process_name}")
        for category, sites in self.web_categories.items():
            for site_name, patterns in sites.items():
                if any(pattern.lower() in window_lower for pattern in patterns):
                    # print(f"Found web category: {category}")
                    return category
        
        # Then check app categories
        for category, apps in self.app_categories.items():
            for app_name, executables in apps.items():
                if process_lower in executables:
                    # print(f"Found app category: {category}")
                    return category
        
        # Browser fallback
        browser_processes = ['chrome.exe', 'firefox.exe', 'msedge.exe', 'opera.exe', 'safari.exe']
        if process_lower in browser_processes:
            # print(f"Uncategorized web activity")
            return "Uncategorized Web"
        
        # print(f"Falling back to Other")
        return "Other"