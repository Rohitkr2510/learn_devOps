# M14 troubleshooting

## Verification failed

Start again from the application base with only the required files. Compare measured image sizes and run an identity check. These test separate properties.

## Missing tools or workspace

Start Docker with Compose 2.23.1 or newer. Run `./devops prepare-offline` once while online to cache the task image and Nginx. Run `./devops doctor` to identify missing tools. If no workspace exists, run `./devops lab start M14` and look for three choices.
