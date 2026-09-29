# 🐳 Docker handleiding

Code en tips hoe ik goed met Docker kan werken.

### Docker termonologie
1. ```docker compose build --no-cache```
2. ```docker compose up -d```
3. ```docker compose logs -f airflow-webserver```


### Docker starten
1. Move the `.devcontainer` folder from `setup/03_optional-docker-environment/` to the current directory (project root).

```bash
mv setup/03_optional-docker-environment/.devcontainer ./
```

2. In Docker Desktop, make sure that **_desktop-linux_ builder** is running and will be used to build the Docker container (see _Docker Desktop_ -> _Change settings_ -> _Builders_ -> _desktop-linux_ -> _..._ -> _Use_)

5. Type `code .` in the terminal to open the project in VS Code. Alternatively, you can launch VS Code and select the project to open from the UI.

6. Install the **Remote Development** extension from the VS Code _Extensions_ menu on the left-hand side.

7. Open the DevContainer.

Since the `.devcontainer` folder is present in the main `LLMs-from-scratch` directory (folders starting with `.` may be invisible in your OS depending on your settings), VS Code should automatically detect it and ask whether you would like to open the project in a devcontainer. If it doesn't, simply press `Ctrl + Shift + P` to open the command palette and start typing `dev containers` to see a list of all DevContainer-specific options.


&nbsp;
> ⚠️ **Note about running as root**
>
> By default, the DevContainer runs as the *root user*. This is not generally recommended for security reasons, but for simplicity in this book's setup, the root configuration is used so that all required packages install cleanly inside the container.
>
> If you try to start Jupyter Lab manually inside the container, you may see this error:
>
>   ```bash
>   Running as root is not recommended. Use --allow-root to bypass.
>   ```
>
>   In this case, you can run:
>
>   ```bash
>   uv run jupyter lab --allow-root
>   ```
>
> - When using VS Code with the Jupyter extension, you usually don't need to start Jupyter Lab manually. Opening notebooks through the extension should work out of the box.
> - Advanced users who prefer stricter security can modify the `.devcontainer.json` to set up a non-root user, but this requires extra configuration and is not necessary for most use cases.



8. Select **Reopen in Container**.

Docker will now begin the process of building the Docker image specified in the `.devcontainer` configuration if it hasn't been built before, or pull the image if it's available from a registry.

The entire process is automated and might take a few minutes, depending on your system and internet speed. Optionally click on "Starting Dev Container (show log)" in the lower right corner of VS Code to see the current built progress.

Once completed, VS Code will automatically connect to the container and reopen the project within the newly created Docker development environment. You will be able to write, execute, and debug code as if it were running on your local machine, but with the added benefits of Docker's isolation and consistency.

&nbsp;
> **Warning:**
> If you are encountering an error during the build process, this is likely because your machine does not support NVIDIA container toolkit because your machine doesn't have a compatible GPU. In this case, edit the `devcontainer.json` file to remove the `"runArgs": ["--runtime=nvidia", "--gpus=all"],` line and run the "Reopen Dev Container" procedure again.

9. Finished.

Once the image has been pulled and built, you should have your project mounted inside the container with all the packages installed, ready for development.

<br>

## Uninstalling the Docker Image

Below are instructions for uninstalling or removing a Docker container and image if you no longer plan to use it. This process does not remove Docker itself from your system but rather cleans up the project-specific Docker artifacts.

1. List all Docker images to find the one associated with your DevContainer:

```bash
docker image ls
```

2. Remove the Docker image using its image ID or name:

```bash
docker image rm [IMAGE_ID_OR_NAME]
```

<br>

## Uninstalling Docker

If you decide that Docker is not for you and wish to uninstall it, see the official documentation [here](https://docs.docker.com/desktop/uninstall/) that outlines the steps for your specific operating system.