FROM php:8.2-fpm-alpine
WORKDIR /var/www/html
RUN apk add --no-cache unzip && docker-php-ext-install pdo_mysql
COPY --from=composer:2 /usr/bin/composer /usr/local/bin/composer
ENV COMPOSER_ALLOW_SUPERUSER=1
COPY composer.json composer.lock ./
RUN composer install --no-dev --prefer-dist --no-interaction --no-scripts --no-autoloader
COPY . .
RUN composer dump-autoload -o --no-dev && chown -R www-data:www-data storage bootstrap/cache
USER www-data
EXPOSE 8000
CMD ["php","artisan","serve","--no-reload","--host=0.0.0.0","--port=8000"]
