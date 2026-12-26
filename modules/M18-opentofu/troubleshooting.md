# M18 troubleshooting

## Verification failed

After a one-server override, exit code 2 means a change is proposed. Code 1 signals an error. The built-in resource tracks its inputs. It cannot observe every manual file edit. The lab checks actual file contents separately.

## Missing tools or workspace

Start Docker with Compose 2.23.1 or newer. Run `./devops prepare-delivery` once while online to cache the application and delivery tools. Run `./devops doctor` to identify missing tools. If no workspace exists, run `./devops lab start M18` and look for three choices.
