from django.core.management.base import BaseCommand
from restaurant.models import MenuItem


class Command(BaseCommand):
    help = "Populate the database with sample menu items"

    def handle(self, *args, **options):
        # Clear existing menu items
        MenuItem.objects.all().delete()

        # Sample menu items data
        menu_items = [
            {
                "name": "Bruschetta",
                "price": 12.99,
                "description": "Fresh tomatoes, basil, and mozzarella on toasted artisan bread with a drizzle of balsamic glaze.",
            },
            {
                "name": "Caesar Salad",
                "price": 14.99,
                "description": "Crisp romaine lettuce, parmesan cheese, croutons, and our house-made Caesar dressing.",
            },
            {
                "name": "Greek Salad",
                "price": 13.99,
                "description": "Fresh cucumber, tomatoes, red onion, olives, and feta cheese with olive oil and herbs.",
            },
            {
                "name": "Grilled Chicken Breast",
                "price": 22.99,
                "description": "Herb-marinated chicken breast served with roasted vegetables and lemon potatoes.",
            },
            {
                "name": "Lemon Herb Salmon",
                "price": 26.99,
                "description": "Fresh Atlantic salmon grilled with lemon, herbs, and served with Mediterranean rice and steamed broccoli.",
            },
            {
                "name": "Margherita Pizza",
                "price": 18.99,
                "description": "Traditional pizza with fresh mozzarella, tomatoes, and basil on our wood-fired crust.",
            },
            {
                "name": "Mediterranean Pasta",
                "price": 19.99,
                "description": "Penne pasta with olives, sun-dried tomatoes, artichokes, and feta cheese in olive oil and herbs.",
            },
            {
                "name": "Moussaka",
                "price": 21.99,
                "description": "Traditional Greek casserole with layers of eggplant, seasoned ground lamb, and béchamel sauce.",
            },
            {
                "name": "Seafood Risotto",
                "price": 24.99,
                "description": "Creamy Arborio rice with fresh shrimp, scallops, and mussels in a white wine sauce.",
            },
            {
                "name": "Tiramisu",
                "price": 8.99,
                "description": "Classic Italian dessert with layers of mascarpone, ladyfingers, and coffee, dusted with cocoa.",
            },
        ]

        # Create menu items
        created_count = 0
        for item_data in menu_items:
            menu_item, created = MenuItem.objects.get_or_create(
                name=item_data["name"],
                defaults={
                    "price": item_data["price"],
                    "description": item_data["description"],
                },
            )
            if created:
                created_count += 1
                self.stdout.write(f"Created: {menu_item.name}")
            else:
                self.stdout.write(f"Already exists: {menu_item.name}")

        self.stdout.write(
            self.style.SUCCESS(f"Successfully populated {created_count} menu items!")
        )
