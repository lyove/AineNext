<?php

return [
    'default' => 'instrument-sans',

    /*
     * 字体全部本地化：@font-face 声明集中在 public/fonts/fonts.css，
     * 字体文件放在 public/fonts/{font-key}/ 下，不再请求任何在线字体服务。
     * preload 指向该字体 latin 子集的 woff2，用于首屏提前下载。
     */
    'options' => [
        'instrument-sans' => [
            'label' => 'Instrument Sans',
            'css_family' => "'Instrument Sans'",
            'preload' => 'fonts/instrument-sans/instrument-sans-latin-400-normal.woff2',
        ],
        'geist' => [
            'label' => 'Geist',
            'css_family' => "'Geist'",
            'preload' => 'fonts/geist/geist-latin-400-600-var.woff2',
        ],
        'inter' => [
            'label' => 'Inter',
            'css_family' => "'Inter'",
            'preload' => 'fonts/inter/inter-latin-400-600-var.woff2',
        ],
        'manrope' => [
            'label' => 'Manrope',
            'css_family' => "'Manrope'",
            'preload' => 'fonts/manrope/manrope-latin-400-600-var.woff2',
        ],
        'plus-jakarta-sans' => [
            'label' => 'Plus Jakarta Sans',
            'css_family' => "'Plus Jakarta Sans'",
            'preload' => 'fonts/plus-jakarta-sans/plus-jakarta-sans-latin-400-600-var.woff2',
        ],
        'outfit' => [
            'label' => 'Outfit',
            'css_family' => "'Outfit'",
            'preload' => 'fonts/outfit/outfit-latin-400-600-var.woff2',
        ],
        'sora' => [
            'label' => 'Sora',
            'css_family' => "'Sora'",
            'preload' => 'fonts/sora/sora-latin-400-600-var.woff2',
        ],
        'urbanist' => [
            'label' => 'Urbanist',
            'css_family' => "'Urbanist'",
            'preload' => 'fonts/urbanist/urbanist-latin-400-600-var.woff2',
        ],
        'nunito-sans' => [
            'label' => 'Nunito Sans',
            'css_family' => "'Nunito Sans'",
            'preload' => 'fonts/nunito-sans/nunito-sans-latin-400-600-var.woff2',
        ],
        'ibm-plex-sans' => [
            'label' => 'IBM Plex Sans',
            'css_family' => "'IBM Plex Sans'",
            'preload' => 'fonts/ibm-plex-sans/ibm-plex-sans-latin-400-600-var.woff2',
        ],
    ],
];
