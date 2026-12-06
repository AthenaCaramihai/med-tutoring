# Use the official Node.js image with Alpine Linux.
# Node 20.19.4 provides a lightweight environment for running Angular.
ARG NODE_VERSION=20.19.4
FROM node:${NODE_VERSION}-alpine

# Set the environment to development.
# This ensures development dependencies (including Angular CLI) are installed.
ENV NODE_ENV=development

# Set the working directory inside the container.
WORKDIR /usr/src/app

# Copy package files separately to optimize Docker layer caching.
COPY package*.json ./

# Install all dependencies, including devDependencies.
# Angular CLI is required to run the development server.
RUN npm ci

# Copy the application source code into the container.
COPY . .

# Expose the port used by the Angular development server.
EXPOSE 4200

# Start Angular and make it accessible outside the container.
# 0.0.0.0 allows access from the host machine through Docker port mapping.
CMD ["npm", "start", "--", "--host", "0.0.0.0", "--port", "4200"]