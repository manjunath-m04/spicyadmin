from django.core.management.base import BaseCommand
from spicyadmin.models import MenuItem


class Command(BaseCommand):
    help = 'Seed MongoDB with 44 restaurant menu items'

    MENU_ITEMS = [
        # Appetizers (7)
        {'name': 'Samosa', 'description': 'Crispy potato and pea filled pastry', 'price': 20.00, 'category': 'appetizers', 'spicy_level': 4, 'ingredients': 'Potatoes, peas, flour, spices'},
        {'name': 'Spring Rolls', 'description': 'Vietnam style spring rolls with shrimp', 'price': 30.00, 'category': 'appetizers', 'spicy_level': 2, 'ingredients': 'Shrimp, rice paper, lettuce, herbs'},
        {'name': 'Pakora', 'description': 'Vegetable fritters with yogurt sauce', 'price': 25.00, 'category': 'appetizers', 'spicy_level': 3, 'ingredients': 'Mixed vegetables, chickpea flour, yogurt'},
        {'name': 'Bruschetta', 'description': 'Toasted bread with tomato and basil', 'price': 28.00, 'category': 'appetizers', 'spicy_level': 1, 'ingredients': 'Bread, tomato, basil, olive oil'},
        {'name': 'Chicken Wings', 'description': 'Spicy buffalo chicken wings', 'price': 35.00, 'category': 'appetizers', 'spicy_level': 5, 'ingredients': 'Chicken wings, buffalo sauce, butter'},
        {'name': 'Cheese Naan', 'description': 'Indian bread stuffed with cheese', 'price': 22.00, 'category': 'appetizers', 'spicy_level': 2, 'ingredients': 'Flour, cheese, butter, salt'},
        {'name': 'Fish Tikka', 'description': 'Marinated fish pieces', 'price': 40.00, 'category': 'appetizers', 'spicy_level': 4, 'ingredients': 'Fish, yogurt, spices, lemon'},

        # Sweets (8)
        {'name': 'Mango Lassi', 'description': 'Sweet mango yogurt drink', 'price': 35.00, 'category': 'sweets', 'spicy_level': 1, 'ingredients': 'Mango, yogurt, honey, cardamom'},
        {'name': 'Gulab Jamun', 'description': 'Milk solid dumplings in sugar syrup', 'price': 50.00, 'category': 'sweets', 'spicy_level': 1, 'ingredients': 'Milk solids, sugar, rose water'},
        {'name': 'Kheer', 'description': 'Rice pudding with cardamom and nuts', 'price': 45.00, 'category': 'sweets', 'spicy_level': 1, 'ingredients': 'Rice, milk, cardamom, nuts'},
        {'name': 'Jalebi', 'description': 'Orange colored sweet pretzel', 'price': 40.00, 'category': 'sweets', 'spicy_level': 1, 'ingredients': 'Flour, sugar, saffron'},
        {'name': 'Barfi', 'description': 'Fudgy milk candy', 'price': 55.00, 'category': 'sweets', 'spicy_level': 1, 'ingredients': 'Condensed milk, butter, nuts'},
        {'name': 'Laddu', 'description': 'Round sweet ball of gram flour', 'price': 48.00, 'category': 'sweets', 'spicy_level': 1, 'ingredients': 'Gram flour, ghee, sugar'},
        {'name': 'Halwa', 'description': 'Carrot or semolina pudding', 'price': 52.00, 'category': 'sweets', 'spicy_level': 1, 'ingredients': 'Carrot/semolina, ghee, sugar, milk'},
        {'name': 'Pistachio Fudge', 'description': 'Creamy pistachio candy', 'price': 60.00, 'category': 'sweets', 'spicy_level': 1, 'ingredients': 'Pistachios, milk, sugar'},

        # Rice Dishes (6)
        {'name': 'Chicken Biryani', 'description': 'Fragrant basmati rice with chicken', 'price': 120.00, 'category': 'rice', 'spicy_level': 3, 'ingredients': 'Chicken, basmati rice, yogurt, spices'},
        {'name': 'Vegetable Biryani', 'description': 'Mixed vegetables with rice', 'price': 95.00, 'category': 'rice', 'spicy_level': 2, 'ingredients': 'Mixed vegetables, basmati rice, spices'},
        {'name': 'Mutton Biryani', 'description': 'Tender mutton with fragrant rice', 'price': 150.00, 'category': 'rice', 'spicy_level': 4, 'ingredients': 'Mutton, basmati rice, yogurt, spices'},
        {'name': 'Prawn Biryani', 'description': 'Shrimp with saffron rice', 'price': 140.00, 'category': 'rice', 'spicy_level': 3, 'ingredients': 'Prawns, basmati rice, saffron, spices'},
        {'name': 'Fried Rice', 'description': 'Egg fried rice with vegetables', 'price': 70.00, 'category': 'rice', 'spicy_level': 2, 'ingredients': 'Rice, eggs, vegetables, soy sauce'},
        {'name': 'Saffron Rice', 'description': 'Fragrant saffron-infused basmati', 'price': 85.00, 'category': 'rice', 'spicy_level': 1, 'ingredients': 'Basmati rice, saffron, ghee'},

        # Main Courses (10)
        {'name': 'Chicken Tikka Masala', 'description': 'Creamy tomato-based curry', 'price': 130.00, 'category': 'mains', 'spicy_level': 3, 'ingredients': 'Chicken, tomato, cream, spices'},
        {'name': 'Butter Chicken', 'description': 'Tender chicken in butter sauce', 'price': 125.00, 'category': 'mains', 'spicy_level': 2, 'ingredients': 'Chicken, butter, cream, tomato'},
        {'name': 'Paneer Tikka Masala', 'description': 'Cheese curry in tomato sauce', 'price': 115.00, 'category': 'mains', 'spicy_level': 2, 'ingredients': 'Paneer, tomato, cream, spices'},
        {'name': 'Dal Makhani', 'description': 'Black lentils in cream sauce', 'price': 85.00, 'category': 'mains', 'spicy_level': 2, 'ingredients': 'Black lentils, cream, butter'},
        {'name': 'Lamb Curry', 'description': 'Slow-cooked lamb in spice gravy', 'price': 140.00, 'category': 'mains', 'spicy_level': 4, 'ingredients': 'Lamb, onion, tomato, spices'},
        {'name': 'Fish Curry', 'description': 'Fish in coconut curry sauce', 'price': 135.00, 'category': 'mains', 'spicy_level': 3, 'ingredients': 'Fish, coconut milk, spices'},
        {'name': 'Tandoori Chicken', 'description': 'Charred spiced chicken', 'price': 120.00, 'category': 'mains', 'spicy_level': 3, 'ingredients': 'Chicken, yogurt, tandoori spices'},
        {'name': 'Chana Masala', 'description': 'Chickpea curry', 'price': 75.00, 'category': 'mains', 'spicy_level': 3, 'ingredients': 'Chickpeas, tomato, onion, spices'},
        {'name': 'Palak Paneer', 'description': 'Spinach and cheese curry', 'price': 105.00, 'category': 'mains', 'spicy_level': 2, 'ingredients': 'Spinach, paneer, cream, spices'},
        {'name': 'Rogan Josh', 'description': 'Aromatic lamb curry', 'price': 135.00, 'category': 'mains', 'spicy_level': 3, 'ingredients': 'Lamb, yogurt, tomato, curry spices'},

        # Desserts (6)
        {'name': 'Chocolate Icecream', 'description': 'Rich chocolate ice cream', 'price': 80.00, 'category': 'desserts', 'spicy_level': 1, 'ingredients': 'Cream, cocoa, sugar'},
        {'name': 'Vanilla Icecream', 'description': 'Classic vanilla ice cream', 'price': 75.00, 'category': 'desserts', 'spicy_level': 1, 'ingredients': 'Cream, vanilla, sugar'},
        {'name': 'Mango Sorbet', 'description': 'Frozen mango dessert', 'price': 70.00, 'category': 'desserts', 'spicy_level': 1, 'ingredients': 'Mango, sugar, water'},
        {'name': 'Custard', 'description': 'Creamy custard dessert', 'price': 150.00, 'category': 'desserts', 'spicy_level': 1, 'ingredients': 'Custard powder, milk, sugar'},
        {'name': 'Brownie', 'description': 'Fudgy chocolate brownie', 'price': 85.00, 'category': 'desserts', 'spicy_level': 1, 'ingredients': 'Chocolate, flour, eggs, butter'},
        {'name': 'Cheesecake', 'description': 'New York style cheesecake', 'price': 95.00, 'category': 'desserts', 'spicy_level': 1, 'ingredients': 'Cream cheese, sugar, eggs'},

        # Drinks (7)
        {'name': 'Masala Chai', 'description': 'Spiced Indian tea', 'price': 30.00, 'category': 'drinks', 'spicy_level': 1, 'ingredients': 'Tea, milk, cardamom, ginger'},
        {'name': 'Mango Juice', 'description': 'Fresh mango juice', 'price': 35.00, 'category': 'drinks', 'spicy_level': 1, 'ingredients': 'Fresh mango, sugar, water'},
        {'name': 'Lassi', 'description': 'Yogurt-based drink', 'price': 32.00, 'category': 'drinks', 'spicy_level': 1, 'ingredients': 'Yogurt, water, sugar'},
        {'name': 'Cucumber Cooler', 'description': 'Refreshing cucumber drink', 'price': 28.00, 'category': 'drinks', 'spicy_level': 1, 'ingredients': 'Cucumber, lime, mint, sugar'},
        {'name': 'Iced Coffee', 'description': 'Cold coffee with cream', 'price': 40.00, 'category': 'drinks', 'spicy_level': 1, 'ingredients': 'Coffee, milk, ice, sugar'},
        {'name': 'Fresh Lemonade', 'description': 'Freshly squeezed lemonade', 'price': 25.00, 'category': 'drinks', 'spicy_level': 1, 'ingredients': 'Lemon, sugar, water'},
        {'name': 'Coconut Water', 'description': 'Fresh coconut water', 'price': 45.00, 'category': 'drinks', 'spicy_level': 1, 'ingredients': 'Fresh coconut'},
    ]

    def handle(self, *args, **options):
        self.stdout.write(self.style.SUCCESS('Starting to seed menu items...'))
        
        # Clear existing items (optional)
        MenuItem.objects.all().delete()
        self.stdout.write(self.style.WARNING('Cleared existing menu items'))
        
        created_count = 0
        for item_data in self.MENU_ITEMS:
            menu_item, created = MenuItem.objects.get_or_create(**item_data)
            if created:
                created_count += 1
                self.stdout.write(f'Created: {menu_item.name}')
        
        self.stdout.write(self.style.SUCCESS(f'\nSuccessfully seeded {created_count} menu items to MongoDB!'))
