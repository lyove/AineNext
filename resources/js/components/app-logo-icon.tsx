import { ImgHTMLAttributes } from 'react';
import { usePage } from '@inertiajs/react';
import { type SharedData } from '@/types/index.d';

export default function AppLogoIcon(props: ImgHTMLAttributes<HTMLImageElement>) {
    const { branding } = usePage<SharedData>().props;
    return <img src={branding.logo_url ?? undefined} {...props} />;
}