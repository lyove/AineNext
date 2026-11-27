<?php

use Illuminate\Foundation\Testing\RefreshDatabase;

uses(RefreshDatabase::class);

it('keeps branding assets inside the images directory', function () {
    expect(config('app.branding.logo'))->toBe('images/logo.svg')
        ->and(config('app.branding.favicon'))->toBe('images/favicon.svg')
        ->and(public_path(config('app.branding.logo')))->toBeFile()
        ->and(public_path(config('app.branding.favicon')))->toBeFile();
});

it('renders the frontend logo from the images directory', function () {
    $this->get('/')
        ->assertOk()
        ->assertSee(asset('images/logo.svg'), false)
        ->assertDontSee('src="/logo.svg"', false);
});
