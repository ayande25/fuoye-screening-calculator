from django.contrib.sitemaps import Sitemap
from django.urls import reverse

from .models import Course


class StaticViewSitemap(Sitemap):
    priority = 1.0
    changefreq = "weekly"

    def items(self):
        return ["checker"]

    def location(self, item):
        return reverse(item)


class CourseSitemap(Sitemap):
    priority = 0.8
    changefreq = "weekly"

    def items(self):
        return Course.objects.all()

    def location(self, obj):
        return reverse(
            "course_requirements",
            kwargs={"course_id": obj.id}
        )