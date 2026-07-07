import shutil, os

# Remove old content in wuxi-tour
content_dir = r'C:\projects\wuxi-tour\src\content'
for sub in ['blog', 'tours']:
    path = os.path.join(content_dir, sub)
    if os.path.exists(path):
        shutil.rmtree(path)
        print(f'Removed {path}')

# Create empty placeholder files to prevent build errors
os.makedirs(os.path.join(content_dir, 'blog'), exist_ok=True)
os.makedirs(os.path.join(content_dir, 'tours'), exist_ok=True)
os.makedirs(os.path.join(content_dir, 'pages'), exist_ok=True)

print('Content dirs cleaned')
