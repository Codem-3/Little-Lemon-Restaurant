# Little Lemon Restaurant Website

A Django web application showcasing the menu and information for Little Lemon restaurant, built as part of a Django course project.

## Features

 **Homepage** with restaurant introduction and navigation to all pages
 **Menu page** displaying menu items in alphabetical order with prices
 **Individual menu item pages** showing detailed information
 **About page** with restaurant story and information  
 **Book page** for reservations and contact information
 **Responsive design** with modern UI/UX
 **Django Admin** interface for managing menu items
 **Footer section** with contact info and hours

## Project Requirements Met

- Homepage has menu link that loads the menu page
- Menu page contains list of menu items  
- Menu items displayed in alphabetical order
- Menu items display with associated prices
- Clickable menu items navigate to individual item pages
- Menu item pages display all information for each item
- Website contains footer section

## Setup Instructions

### Prerequisites

- Python 3.8 or higher
- Django 4.2.7
- Pillow (for image handling)

### Installation

1. **Clone or download the project**

   ```bash
   cd your-project-directory
   ```

2. **Install dependencies**

   ```bash
   pip install -r requirements.txt
   ```

3. **Run database migrations**

   ```bash
   python manage.py migrate
   ```

4. **Create a superuser (optional - already created with username: admin)**

   ```bash
   python manage.py createsuperuser
   ```

5. **Populate sample menu data**

   ```bash
   python manage.py populate_menu
   ```

6. **Start the development server**

   ```bash
   python manage.py runserver
   ```

7. **Access the website**
   - Website: <http://127.0.0.1:8000/>
   - Admin panel: <http://127.0.0.1:8000/admin/>

## Default Admin Credentials

- **Username:** admin
- **Password:** (not set - you can set it via Django admin or create a new superuser)

## Project Structure

```
littlelemon/
├── restaurant/                 # Main app
│   ├── models.py              # MenuItem model
│   ├── views.py               # View functions
│   ├── admin.py               # Admin configuration
│   ├── urls.py                # App URL patterns
│   ├── templates/restaurant/   # HTML templates
│   └── management/            # Custom management commands
├── littlelemon/               # Project settings
│   ├── settings.py            # Django settings
│   └── urls.py                # Main URL configuration
├── static/                    # Static files
├── media/                     # User uploaded files
└── manage.py                  # Django management script
```

## Menu Management

### Adding Menu Items via Django Admin

1. Go to <http://127.0.0.1:8000/admin/>
2. Log in with superuser credentials
3. Click on "Menu items" under the Restaurant section
4. Click "Add menu item" to create new items
5. Fill in the required fields:
   - **Name:** Menu item name
   - **Price:** Item price (decimal format)
   - **Description:** Detailed description
   - **Image:** Upload an image (optional)

### Menu Item Fields

- **Name:** The name of the dish (used for alphabetical sorting)
- **Price:** Price in decimal format (e.g., 12.99)
- **Description:** Full description of the dish and ingredients
- **Image:** Optional image file (uploaded to media/menu_items/)

## License

This is an educational project created for learning purposes.
