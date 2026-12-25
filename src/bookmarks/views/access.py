from django.http import Http404

from bookmarks.models import ApiToken, Bookmark, BookmarkAsset, BookmarkBundle, Toast
from bookmarks.type_defs import HttpRequest


def bookmark_read(request: HttpRequest, bookmark_id: int | str):
    try:
        bookmark = Bookmark.objects.get(pk=int(bookmark_id))
    except Bookmark.DoesNotExist:
        raise Http404("El marcador no existe") from None

    is_owner = bookmark.owner == request.user
    is_shared = (
        request.user.is_authenticated
        and bookmark.shared
        and bookmark.owner.profile.enable_sharing
    )
    is_public_shared = bookmark.shared and bookmark.owner.profile.enable_public_sharing
    if not is_owner and not is_shared and not is_public_shared:
        raise Http404("El marcador no existe")
    if request.method == "POST" and not is_owner:
        raise Http404("El marcador no existe")

    return bookmark


def bookmark_write(request: HttpRequest, bookmark_id: int | str):
    try:
        return Bookmark.objects.get(pk=bookmark_id, owner=request.user)
    except Bookmark.DoesNotExist:
        raise Http404("El marcador no existe") from None


def bundle_read(request: HttpRequest, bundle_id: int | str):
    return bundle_write(request, bundle_id)


def bundle_write(request: HttpRequest, bundle_id: int | str):
    try:
        return BookmarkBundle.objects.get(pk=bundle_id, owner=request.user)
    except BookmarkBundle.DoesNotExist, ValueError:
        raise Http404("El paquete no existe") from None


def asset_read(request: HttpRequest, asset_id: int | str):
    try:
        asset = BookmarkAsset.objects.get(pk=asset_id)
    except BookmarkAsset.DoesNotExist:
        raise Http404("El archivo no existe") from None

    bookmark_read(request, asset.bookmark_id)
    return asset


def asset_write(request: HttpRequest, asset_id: int | str):
    try:
        return BookmarkAsset.objects.get(pk=asset_id, bookmark__owner=request.user)
    except BookmarkAsset.DoesNotExist:
        raise Http404("El archivo no existe") from None


def toast_write(request: HttpRequest, toast_id: int | str):
    try:
        return Toast.objects.get(pk=toast_id, owner=request.user)
    except Toast.DoesNotExist:
        raise Http404("El toast no existe") from None


def api_token_write(request: HttpRequest, token_id: int | str):
    try:
        return ApiToken.objects.get(id=token_id, user=request.user)
    except ApiToken.DoesNotExist, ValueError:
        raise Http404("El token de API no existe") from None
