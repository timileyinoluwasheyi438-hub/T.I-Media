from django.core.management.base import BaseCommand
from portfolio.models import Project, Testimonial, Tool, PricingPackage, AboutInfo, SiteSettings


class Command(BaseCommand):
    help = 'Populate the database with sample data'

    def handle(self, *args, **kwargs):
        # Site Settings
        SiteSettings.objects.get_or_create(pk=1, defaults={
            'site_title': 'TI Media',
            'tagline': 'Videography & Video Editing',
            'email': 'hello@timedia.com',
            'location': 'Available Worldwide',
            'whatsapp_number': '2348012345678',
            'whatsapp_message': "Hi, I'm interested in your video editing services.",
            'instagram_url': 'https://instagram.com',
            'tiktok_url': 'https://tiktok.com',
            'youtube_url': 'https://youtube.com',
            'twitter_url': 'https://twitter.com',
            'facebook_url': 'https://facebook.com',
            'linkedin_url': 'https://linkedin.com',
            'hero_quote': "The story isn't written on set. It's finished on the timeline.",
            'hero_subtitle': "Specializing in videography and video editing, producing clean, cinematic, and impactful visuals for brands, businesses, content creators and individuals.",
            'cta_text': "Send over your footage, your deadline, and the feeling you're going for. I'll tell you honestly if I'm the right cut for it.",
        })
        self.stdout.write(self.style.SUCCESS('Site settings created'))

        # About Info
        AboutInfo.objects.get_or_create(pk=1, defaults={
            'bio': "TI Media specializes in videography and video editing, producing clean, cinematic, and impactful visuals for brands, businesses, content creators and individuals. Our focus is on creating content that is both visually appealing and purpose-driven.\n\nFrom music videos to brand films, we bring stories to life through intentional editing and cinematic composition.",
        })
        self.stdout.write(self.style.SUCCESS('About info created'))

        # Tools
        tools_data = [
            {'name': 'DaVinci Resolve', 'order': 1},
            {'name': 'Adobe Premiere Pro', 'order': 2},
            {'name': 'Final Cut Pro', 'order': 3},
            {'name': 'After Effects', 'order': 4},
            {'name': 'FilmConvert', 'order': 5},
            {'name': 'Color Finale', 'order': 6},
        ]
        for t in tools_data:
            Tool.objects.get_or_create(name=t['name'], defaults=t)
        self.stdout.write(self.style.SUCCESS(f'{len(tools_data)} tools created'))

        # Projects
        projects_data = [
            {
                'title': 'Afterglow',
                'slug': 'afterglow',
                'category': 'music_video',
                'year': 2026,
                'description': 'A single-take performance piece cut against a rising score — every jump timed to the drop.',
                'short_desc': 'A single-take performance piece cut against a rising score.',
                'client': 'Northline Records',
                'duration': '4:32',
                'is_featured': True,
                'order': 1,
            },
            {
                'title': 'Azure Coast',
                'slug': 'azure-coast',
                'category': 'documentary',
                'year': 2025,
                'description': 'Six weeks of footage distilled into eleven minutes — paced like a slow exhale.',
                'short_desc': 'Six weeks of footage distilled into eleven minutes.',
                'client': 'Independent',
                'duration': '11:00',
                'is_featured': True,
                'order': 2,
            },
            {
                'title': 'Still Point',
                'slug': 'still-point',
                'category': 'brand_film',
                'year': 2025,
                'description': 'A quiet product story built on negative space, restraint, and a single held note.',
                'short_desc': 'A quiet product story built on negative space and restraint.','client': 'Atelier Ceramics',
                'duration': '3:45',
                'is_featured': True,
                'order': 3,
            },
        ]
        for p in projects_data:
            Project.objects.get_or_create(slug=p['slug'], defaults=p)
        self.stdout.write(self.style.SUCCESS(f'{len(projects_data)} projects created'))

        # Testimonials
        testimonials_data = [
            {
                'quote': "TI Media doesn't just cut footage — they sculpt emotion. The way they found the heartbeat in our documentary changed everything.",
                'author_name': 'Marcus Chen',
                'author_role': 'Director, Azure Coast',
                'is_featured': True,
                'order': 1,
            },
            {
                'quote': "Working with TI Media felt like having a co-director in the edit. They understood the vision before I even explained it.",
                'author_name': 'Amara Okafor',
                'author_role': 'Creative Director, Northline Records',
                'is_featured': True,
                'order': 2,
            },
            {
                'quote': "The pacing was unreal. Every cut landed exactly where it needed to. TI Media has an ear for rhythm that most editors spend decades developing.",
                'author_name': 'David Park',
                'author_role': 'Filmmaker, Studio Halide',
                'is_featured': True,
                'order': 3,
            },
        ]
        for t in testimonials_data:
            Testimonial.objects.get_or_create(
                author_name=t['author_name'],
                author_role=t['author_role'],
                defaults=t
            )
        self.stdout.write(self.style.SUCCESS(f'{len(testimonials_data)} testimonials created'))

        # Pricing Packages
        pricing_data = [
            {'title': 'Basic Edit', 'duration': 'Up to 3 minutes', 'price': 30, 'description': 'Quick turnaround for short-form content, social media clips, and simple edits.', 'is_featured': False, 'order': 1},
            {'title': 'Standard Edit', 'duration': 'Up to 10 minutes', 'price': 80, 'description': 'Full editing with color grading, sound design, and two revision rounds.', 'is_featured': True, 'order': 2},
            {'title': 'Premium Edit', 'duration': 'Up to 30 minutes', 'price': 200, 'description': 'Cinematic editing, advanced color grading, motion graphics, and unlimited revisions.', 'is_featured': False, 'order': 3},
        ]
        for p in pricing_data:
            PricingPackage.objects.get_or_create(title=p['title'], defaults=p)
        self.stdout.write(self.style.SUCCESS(f'{len(pricing_data)} pricing packages created'))

        self.stdout.write(self.style.SUCCESS('Sample data loaded successfully!'))
