
import pandas as pd
import random

# Define categories and priorities
CATEGORIES = ['UI', 'Backend', 'Performance', 'Security', 'Database']
PRIORITIES = ['Low', 'Medium', 'High', 'Critical']

# Define sample templates for bug titles and descriptions
TEMPLATES = [
    ("Button not working on {page} page", "When I click the {component} button on the {page} page, nothing happens.", "UI", "High"),
    ("App crashes when {action}", "The application crashes immediately when I try to {action}.", "Backend", "Critical"),
    ("Slow loading time on {page}", "The {page} page takes more than 10 seconds to load.", "Performance", "Medium"),
    ("SQL injection vulnerability in {endpoint}", "I found a potential SQL injection vulnerability in the {endpoint} endpoint.", "Security", "Critical"),
    ("Data not saving to database", "When I submit the form, the data is not being persisted to the database.", "Database", "High"),
    ("Typo in {page} header", "There is a spelling mistake in the header of the {page} page.", "UI", "Low"),
    ("API returns 500 error on {endpoint}", "Calling the {endpoint} API results in a 500 Internal Server Error.", "Backend", "High"),
    ("Memory leak in {component}", "The {component} seems to be consuming increasing amounts of memory over time.", "Performance", "High"),
    ("Unauthorized access to {page}", "I can access the {page} page without being logged in.", "Security", "Critical"),
    ("Login fails with correct credentials", "I cannot log in even though I am using the correct username and password.", "Backend", "Critical"),
    ("Search results are irrelevant", "The search functionality returns results that do not match the query.", "Backend", "Medium"),
    ("Image not displaying on {page}", "The hero image on the {page} is broken.", "UI", "Low"),
    ("Database connection timeout", "Intermittently getting connection timeouts when connecting to the DB.", "Database", "High"),
    ("Export to CSV fails", "Clicking export results in an empty file.", "Backend", "Medium"),
    ("Mobile view alignment issue", "The menu is misaligned on mobile devices.", "UI", "Medium"),
]

PAGES = ['Home', 'Dashboard', 'Settings', 'Profile', 'Login']
COMPONENTS = ['Submit', 'Cancel', 'Upload', 'Download', 'Navigation']
ACTIONS = ['saving a file', 'logging out', 'navigating to dashboard', 'updating profile']
ENDPOINTS = ['/api/v1/users', '/api/v1/orders', '/api/v1/auth', '/api/v1/search']

def generate_synthetic_data(num_samples=500):
    data = []
    for _ in range(num_samples):
        template, desc_template, category, priority = random.choice(TEMPLATES)
        
        # Fill placeholders randomly
        title = template.format(page=random.choice(PAGES), component=random.choice(COMPONENTS), 
                                action=random.choice(ACTIONS), endpoint=random.choice(ENDPOINTS))
        description = desc_template.format(page=random.choice(PAGES), component=random.choice(COMPONENTS), 
                                           action=random.choice(ACTIONS), endpoint=random.choice(ENDPOINTS))
        
        # Add some noise/randomness to category and priority to make it more realistic (optional)
        # keeping it clean for this baseline
        
        data.append({
            'title': title,
            'description': description,
            'category': category,
            'priority': priority
        })
    
    return pd.DataFrame(data)

if __name__ == "__main__":
    import os
    # Ensure correct path regardless of where script is run from
    script_dir = os.path.dirname(os.path.abspath(__file__))
    output_dir = os.path.join(script_dir, "../data")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "bug_reports.csv")
    
    df = generate_synthetic_data(1000)
    df.to_csv(output_path, index=False)
    print(f"Generated {len(df)} samples and saved to {output_path}")
