<?php
if (!defined('GYN_TRAER')) { http_response_code(404); exit; }
// Busca candidatas en Wikimedia Commons para _img/consultas.json y escribe _img/candidatas.json
$Q = json_decode(@file_get_contents(__DIR__ . '/consultas.json'), true) ?: [];
$outf = __DIR__ . '/candidatas.json';
$out = json_decode(@file_get_contents($outf), true) ?: [];
function g($u) {
  $ch = curl_init($u);
  curl_setopt_array($ch, [CURLOPT_RETURNTRANSFER => true, CURLOPT_TIMEOUT => 40,
    CURLOPT_USERAGENT => 'GynecolopediaImages/1.0 (https://gynecolopedia.com/)']);
  $b = curl_exec($ch); $c = curl_getinfo($ch, CURLINFO_HTTP_CODE); curl_close($ch);
  return $c == 200 ? json_decode($b, true) : ['_err' => $c];
}
$t0 = time();
$GLOBALS['busq_faltan'] = 0;
foreach ($Q as $k => $q) {
  if (isset($out[$k])) continue;
  if (time() - $t0 > 25) { $GLOBALS['busq_faltan']++; continue; }
  $s = g('https://commons.wikimedia.org/w/api.php?' . http_build_query(['action' => 'query', 'generator' => 'search',
    'gsrsearch' => $q . ' filetype:bitmap', 'gsrnamespace' => 6, 'gsrlimit' => 6, 'prop' => 'imageinfo',
    'iiprop' => 'url|size|mime|extmetadata', 'iiurlwidth' => 1280, 'format' => 'json']));
  if (isset($s['_err'])) { $out['_err'][] = "$k " . $s['_err']; $GLOBALS['busq_faltan']++; if ($s['_err'] == 429) sleep(5); continue; }
  $r = [];
  foreach (($s['query']['pages'] ?? []) as $p) {
    $ii = $p['imageinfo'][0] ?? null; if (!$ii) continue;
    $m = $ii['extmetadata'] ?? [];
    $v = function($n) use ($m) { return trim(strip_tags($m[$n]['value'] ?? '')); };
    $r[] = ['i' => $p['index'] ?? 99, 'file' => substr($p['title'], 5), 'thumb' => $ii['thumburl'] ?? $ii['url'], 'w' => $ii['thumbwidth'] ?? $ii['width'],
      'h' => $ii['thumbheight'] ?? $ii['height'], 'ow' => $ii['width'], 'mime' => $ii['mime'], 'license' => $v('LicenseShortName'), 'license_url' => $v('LicenseUrl'),
      'artist' => mb_substr($v('Artist'), 0, 200), 'page' => $ii['descriptionurl'], 'desc' => mb_substr($v('ImageDescription'), 0, 200)];
  }
  usort($r, function($a, $b) { return $a['i'] <=> $b['i']; });
  $out[$k] = $r;
  file_put_contents($outf, json_encode($out, JSON_UNESCAPED_UNICODE | JSON_PRETTY_PRINT));
  sleep(1);
}
file_put_contents($outf, json_encode($out, JSON_UNESCAPED_UNICODE | JSON_PRETTY_PRINT));
