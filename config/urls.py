from django.contrib import admin
from django.contrib.sitemaps.views import sitemap
from django.conf import settings
from django.urls import path, include

from screening.sitemaps import StaticViewSitemap, CourseSitemap


sitemaps = {
    "static": StaticViewSitemap,
    "courses": CourseSitemap,
}


urlpatterns = [
    path(
        "admin/",
        admin.site.urls
    ),

    path(
        "",
        include("screening.urls")
    ),

    path(
        "sitemap.xml",
        sitemap,
        {"sitemaps": sitemaps},
        name="django.contrib.sitemaps.views.sitemap"
    ),
]