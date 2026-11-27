@php
    $installerCss = (string) file_get_contents(base_path('installer/resources/assets/install.css'));
    $installerLogo = 'data:image/svg+xml;base64,'.base64_encode((string) file_get_contents(base_path('installer/resources/assets/logo.svg')));
    $installerFavicon = 'data:image/svg+xml;base64,'.base64_encode((string) file_get_contents(base_path('installer/resources/assets/favicon.svg')));

    $installerFontFaces = '';
    foreach ([400, 500, 600] as $fontWeight) {
        $fontFile = base_path("public/fonts/instrument-sans/instrument-sans-latin-{$fontWeight}-normal.woff2");

        if (! is_file($fontFile)) {
            continue;
        }

        $installerFontFaces .= sprintf(
            "@font-face{font-family:'Instrument Sans';font-style:normal;font-weight:%d;font-stretch:100%%;font-display:swap;src:url(data:font/woff2;base64,%s) format('woff2');}",
            $fontWeight,
            base64_encode((string) file_get_contents($fontFile))
        );
    }
@endphp
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>@yield('title', 'Install') — AineNext</title>
    <link rel="icon" href="{{ $installerFavicon }}" type="image/svg+xml">
    <style>{!! $installerFontFaces !!}{!! $installerCss !!}</style>
</head>
<body>
<div class="shell">
    <div class="brand">
        <div class="brand-mark">
            <img src="{{ $installerLogo }}" width="32" height="32" alt="AineNext">
        </div>
        <div class="brand-text">
            <strong>AineNext</strong>
            <span>Web installer</span>
        </div>
    </div>
    <div class="card">
        @yield('content')
    </div>
</div>
</body>
</html>
