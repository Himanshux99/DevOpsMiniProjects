FROM node:22

WORKDIR /usr/src/app

COPY package.json /usr/src/app/
COPY package-lock.json /usr/src/app/

RUN npm ci

EXPOSE 5173

COPY . /usr/src/app/

CMD ["npm","run","dev","--","--host"]