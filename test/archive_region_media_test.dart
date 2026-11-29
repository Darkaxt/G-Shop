import 'dart:convert';
import 'package:flutter_test/flutter_test.dart';
import 'package:image/image.dart' as img;
import 'package:g_shop/models/scraped_metadata.dart';
import 'package:g_shop/services/metadata/catalogue_publisher.dart';
import 'package:g_shop/services/metadata/metadata_artwork_cache.dart';
import 'package:g_shop/services/metadata/metadata_cloud_library.dart';

// An edition without classified regions publishes the faces of its archives'
// No-Intro market, and keeps what the unclassified selection already shipped.
void main() {
  Map<String, Object?> row(List<MetadataMedia> media, String archive,
          {List<String> regions = const []}) =>
      {
        'edition_id': 'ed',
        'provider_id': 'screenscraper',
        'record_json': jsonEncode(MetadataRecord(
                gameId: 'game',
                editionId: 'ed',
                platformId: 'nes',
                providerId: 'screenscraper',
                providerGameId: '1',
                retrievedAt: DateTime.utc(2026, 11, 29),
                refreshGeneration: 1,
                matchMethod: 'test',
                titles: const [],
                media: media)
            .toJson()),
        'edition_json': jsonEncode({
          'id': 'ed',
          'gameId': 'game',
          'providerIds': {},
          'regions': regions,
          'languages': [],
          'tags': [],
          'translatedLanguages': [],
          'members': [],
          'evidence': [],
        }),
        'artifacts_json': jsonEncode([
          {'displayPath': 'Public (iNES2)/$archive'}
        ]),
      };
  MetadataMedia m(String type, String region) =>
      MetadataMedia(type: type, url: 'https://x/$type-$region', region: region);

  test('archive region selects among several regional faces', () {
    final resources = MetadataCloudLibrary.resources({
      'platform': 'nes',
      'records': [
        row([
          m('box-2D', 'eu'),
          m('box-2D-back', 'eu'),
          m('box-2D-back', 'us'),
          m('box-2D-back', 'ss'),
        ], "Barker Bill's Trick Shooting (Europe).7z")
      ],
    });
    expect(resources['box.png']?.url, 'https://x/box-2D-eu');
    expect(resources['box-back.png']?.url, 'https://x/box-2D-back-eu');
  });

  test('a single other-region face is still kept', () {
    final resources = MetadataCloudLibrary.resources({
      'platform': 'nes',
      'records': [
        row([m('box-2D', 'us'), m('box-2D-back', 'eu')], 'Game (USA).7z')
      ],
    });
    expect(resources['box.png']?.url, 'https://x/box-2D-us');
    expect(resources['box-back.png']?.url, 'https://x/box-2D-back-eu');
  });

  test('the archive region never trades a 2D front for a 3D render', () {
    final resources = MetadataCloudLibrary.resources({
      'platform': 'gba',
      'records': [
        row([m('box-2D', 'fr'), m('box-3D', 'wor')],
            'Racing Fever (World) (En,De,Es,It) (Evercade).7z')
      ],
    });
    expect(resources['box.png']?.url, 'https://x/box-2D-fr');
  });

  test('a front inferred from the label never replaces a stored front', () {
    final label = MetadataMedia(
        type: 'support-texture',
        region: 'eu',
        providerReference: ScreenScraperMediaReference(
            providerGameId: '1',
            providerPlatformId: 12,
            mediaType: 'support-texture',
            region: 'eu'));
    final resources = MetadataCloudLibrary.resources({
      'platform': 'gba',
      'records': [
        row([m('box-2D', 'fr'), label], 'Racing Fever (World) (Evercade).7z')
      ],
    });
    expect(resources['box.png']?.url, 'https://x/box-2D-fr');
  });

  test('classified regions win over the archive tag', () {
    final resources = MetadataCloudLibrary.resources({
      'platform': 'nes',
      'records': [
        row([m('box-2D-back', 'eu'), m('box-2D-back', 'us')],
            'Game (Europe).7z',
            regions: ['us'])
      ],
    });
    expect(resources['box-back.png']?.url, 'https://x/box-2D-back-us');
  });

  test('a flat placeholder back yields to another region', () {
    final green = m('box-2D-back', 'eu');
    final resources = MetadataCloudLibrary.resources({
      'platform': 'nes',
      'records': [
        row([m('box-2D', 'eu'), green, m('box-2D-back', 'us')],
            'Game (Europe).7z')
      ],
    }, placeholders: {
      MetadataArtworkCache.key(green)
    });
    expect(resources['box-back.png']?.url, 'https://x/box-2D-back-us');
  });

  test('flat image detection', () {
    final flat = img.Image(width: 300, height: 200)
      ..clear(img.ColorRgb8(0, 255, 0));
    expect(CataloguePublisher.isFlatImage(img.encodePng(flat)), isTrue);
    final art = img.Image(width: 300, height: 200);
    for (final px in art) {
      px
        ..r = (px.x * 7) % 256
        ..g = (px.y * 5) % 256
        ..b = (px.x * px.y) % 256;
    }
    expect(CataloguePublisher.isFlatImage(img.encodePng(art)), isFalse);
  });

  test('archive region tags', () {
    String a(String name) => jsonEncode([
          {'displayPath': 'Disk System/$name'}
        ]);
    expect(
        MetadataCloudLibrary.archiveRegions([a('X (USA, Europe) (Rev 1).7z')]),
        ['us', 'eu']);
    expect(
        MetadataCloudLibrary.archiveRegions([a('X (Japan) (En).7z')]), ['jp']);
    expect(MetadataCloudLibrary.archiveRegions([a('X (Proto).7z')]), isEmpty);
    expect(
        MetadataCloudLibrary.archiveRegions(
            [a('X (Japan).7z'), a('X (USA).7z')]),
        isEmpty);
  });
}
