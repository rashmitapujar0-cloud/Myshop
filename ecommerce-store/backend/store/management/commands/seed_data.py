from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from store.models import Category, Product

class Command(BaseCommand):
    help = 'Seeds database with initial categories, products, and admin user'

    def handle(self, *args, **options):
        self.stdout.write(self.style.NOTICE('Seeding database...'))

        # Create Admin user
        if not User.objects.filter(username='admin').exists():
            admin = User.objects.create_superuser('admin', 'admin@example.com', 'admin123')
            admin.first_name = 'Admin'
            admin.last_name = 'User'
            admin.save()
            self.stdout.write(self.style.SUCCESS('Superuser created: admin / admin123'))
        else:
            self.stdout.write(self.style.NOTICE('Superuser "admin" already exists.'))

        # Create Demo user
        if not User.objects.filter(username='demouser').exists():
            demo = User.objects.create_user('demouser', 'demo@example.com', 'demo123')
            demo.first_name = 'Alex'
            demo.last_name = 'Morgan'
            demo.save()
            demo.profile.phone = '+1 (555) 234-5678'
            demo.profile.address = '742 Evergreen Terrace'
            demo.profile.city = 'Springfield'
            demo.profile.state = 'IL'
            demo.profile.zip_code = '62701'
            demo.profile.save()
            self.stdout.write(self.style.SUCCESS('Demo user created: demouser / demo123'))

        # Categories
        categories_data = [
            {
                'name': 'Electronics',
                'description': 'Latest gadgets, audio gear, smart devices, and accessories.',
                'image_url': 'https://images.unsplash.com/photo-1498049794561-7780e7231661?w=800&auto=format&fit=crop&q=80'
            },
            {
                'name': 'Fashion & Apparel',
                'description': 'Trending clothing, stylish footwear, and premium accessories.',
                'image_url': 'https://images.unsplash.com/photo-1445205170230-053b83016050?w=800&auto=format&fit=crop&q=80'
            },
            {
                'name': 'Home & Living',
                'description': 'Modern furniture, home decor, lighting, and kitchen essentials.',
                'image_url': 'https://images.unsplash.com/photo-1616486338812-3dadae4b4ace?w=800&auto=format&fit=crop&q=80'
            },
            {
                'name': 'Books & Media',
                'description': 'Bestselling novels, educational reads, audiobooks, and vinyl records.',
                'image_url': 'https://images.unsplash.com/photo-1512820790803-83ca734da794?w=800&auto=format&fit=crop&q=80'
            }
        ]

        cat_objs = {}
        for cat in categories_data:
            obj, created = Category.objects.get_or_create(
                name=cat['name'],
                defaults={'description': cat['description'], 'image_url': cat['image_url']}
            )
            cat_objs[cat['name']] = obj
            if created:
                self.stdout.write(self.style.SUCCESS(f'Category created: {obj.name}'))

        # Products
        products_data = [
            # Electronics
            {
                'category': cat_objs['Electronics'],
                'name': 'Wireless Active Noise Cancelling Headphones',
                'description': 'Experience immersive, studio-quality sound with 40-hour battery life, ergonomic memory foam earcups, and dual noise-cancelling mics.',
                'price': 199.99,
                'stock': 25,
                'image_url': 'https://images.unsplash.com/photo-1505740420928-5e560c06d30e?w=800&auto=format&fit=crop&q=80'
            },
            {
                'category': cat_objs['Electronics'],
                'name': 'Pro Smartwatch with Heart & Sleep Tracking',
                'description': 'Track your workouts, heart rate, oxygen level, and sleep quality with crisp OLED touchscreen, water resistance up to 50m, and 7-day battery life.',
                'price': 149.50,
                'stock': 18,
                'image_url': 'https://images.unsplash.com/photo-1523275335684-37898b6baf30?w=800&auto=format&fit=crop&q=80'
            },
            {
                'category': cat_objs['Electronics'],
                'name': 'Ultra-Portable Bluetooth Speaker',
                'description': 'Deep bass, 360-degree room-filling audio in a waterproof rugged IP67 design. Perfect for outdoor adventures and poolside playlists.',
                'price': 79.99,
                'stock': 40,
                'image_url': 'https://images.unsplash.com/photo-1608043152269-423dbba4e7e1?w=800&auto=format&fit=crop&q=80'
            },
            {
                'category': cat_objs['Electronics'],
                'name': 'Mechanical Gaming Keyboard RGB',
                'description': 'Tactile mechanical switches, customizable RGB backlighting per key, detachable Type-C braided cable, and durable aluminum top frame.',
                'price': 89.95,
                'stock': 15,
                'image_url': 'https://images.unsplash.com/photo-1587829741301-dc798b83add3?w=800&auto=format&fit=crop&q=80'
            },

            # Fashion & Apparel
            {
                'category': cat_objs['Fashion & Apparel'],
                'name': 'Classic Leather Bomber Jacket',
                'description': 'Handcrafted from 100% genuine full-grain leather. Features a soft satin inner lining, heavy-duty brass zippers, and rib-knit cuffs.',
                'price': 249.00,
                'stock': 10,
                'image_url': 'https://images.unsplash.com/photo-1551028719-00167b16eac5?w=800&auto=format&fit=crop&q=80'
            },
            {
                'category': cat_objs['Fashion & Apparel'],
                'name': 'Minimalist Urban Canvas Sneakers',
                'description': 'Breathable organic canvas upper, padded collar, and flexible vulcanized rubber outsole for ultimate all-day urban walking comfort.',
                'price': 65.00,
                'stock': 30,
                'image_url': 'https://images.unsplash.com/photo-1549298916-b41d501d3772?w=800&auto=format&fit=crop&q=80'
            },
            {
                'category': cat_objs['Fashion & Apparel'],
                'name': 'Polarized Designer Sunglasses',
                'description': 'Lightweight titanium alloy frame with UV400 anti-glare polarized lenses. Provides 100% protection against harmful UVA/UVB rays.',
                'price': 110.00,
                'stock': 20,
                'image_url': 'https://images.unsplash.com/photo-1511499767150-a48a237f0083?w=800&auto=format&fit=crop&q=80'
            },

            # Home & Living
            {
                'category': cat_objs['Home & Living'],
                'name': 'Nordic Modern Accent Armchair',
                'description': 'Elegant Scandinavian design with solid oak legs and stain-resistant velvet upholstery. A striking focal point for living rooms or home offices.',
                'price': 299.99,
                'stock': 8,
                'image_url': 'https://images.unsplash.com/photo-1567538096630-e0c55bd6374c?w=800&auto=format&fit=crop&q=80'
            },
            {
                'category': cat_objs['Home & Living'],
                'name': 'Smart LED Mood Desk Lamp',
                'description': 'Dimmable color temperatures (2700K - 6500K), built-in Qi wireless phone charger pad, and touch slider control panel.',
                'price': 45.99,
                'stock': 35,
                'image_url': 'https://images.unsplash.com/photo-1507473885765-e6ed057f782c?w=800&auto=format&fit=crop&q=80'
            },
            {
                'category': cat_objs['Home & Living'],
                'name': 'Ceramic Pour-Over Coffee Dripper Set',
                'description': 'Hand-crafted heat-retentive ceramic dripper set with a heat-resistant glass carafe. Includes 50 eco-friendly unbleached paper filters.',
                'price': 38.50,
                'stock': 22,
                'image_url': 'https://images.unsplash.com/photo-1517256064527-09c73fc73e38?w=800&auto=format&fit=crop&q=80'
            },

            # Books & Media
            {
                'category': cat_objs['Books & Media'],
                'name': 'The Creative Habit: Master Everyday Inspiration',
                'description': 'Hardcover edition by renowned creator. Inspiring insights and daily practical exercises to unlock creativity and discipline.',
                'price': 24.95,
                'stock': 50,
                'image_url': 'https://images.unsplash.com/photo-1544716278-ca5e3f4abd8c?w=800&auto=format&fit=crop&q=80'
            },
            {
                'category': cat_objs['Books & Media'],
                'name': 'Retro Hi-Fi Turntable Vinyl Player',
                'description': 'Belt-driven 3-speed turntable with built-in stereo speakers, Bluetooth wireless connectivity, and RCA audio output.',
                'price': 129.99,
                'stock': 12,
                'image_url': 'https://images.unsplash.com/photo-1539185441755-769473a23570?w=800&auto=format&fit=crop&q=80'
            }
        ]

        for prod in products_data:
            obj, created = Product.objects.get_or_create(
                name=prod['name'],
                category=prod['category'],
                defaults={
                    'description': prod['description'],
                    'price': prod['price'],
                    'stock': prod['stock'],
                    'image_url': prod['image_url']
                }
            )
            if created:
                self.stdout.write(self.style.SUCCESS(f'Product created: {obj.name} (₹{obj.price})'))

        self.stdout.write(self.style.SUCCESS('Database successfully seeded!'))
