CREATE TABLE IF NOT EXISTS users(
	user_id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
	username VARCHAR(100) NOT NULL,
	email VARCHAR(255) UNIQUE NOT NULL,
	password_hash TEXT,
	created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
CREATE TABLE IF NOT EXISTS media(
	media_id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
	title VARCHAR(255) NOT NULL,
	media_type VARCHAR(50) NOT NULL
		CHECK (media_type IN('movie','web_show','song')) ,
	genre VARCHAR(100),
	release_year INTEGER,
	created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
CREATE TABLE IF NOT EXISTS reviews(
	review_id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
	user_id INTEGER NOT NULL,
	media_id INTEGER NOT NULL,
	rating INTEGER NOT NULL
		CHECK (rating BETWEEN 0 AND 5) ,
	comment TEXT,
	created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
	CONSTRAINT fk_review_user
		FOREIGN KEY (user_id) REFERENCES users(user_id),
	CONSTRAINT fk_review_media
		FOREIGN KEY (media_id) REFERENCES media(media_id)
);
CREATE TABLE IF NOT EXISTS favorites(
	favorite_id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
	user_id INTEGER NOT NULL,
	media_id INTEGER NOT NULL,
	CONSTRAINT fk_favorite_user
		FOREIGN KEY (user_id) REFERENCES users(user_id),
	CONSTRAINT fk_favorite_media
		FOREIGN KEY (media_id) REFERENCES media(media_id),
	CONSTRAINT unique_user_favorite
		UNIQUE(user_id,media_id)
);
CREATE TABLE IF NOT EXISTS notifications(
	notification_id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
	user_id INTEGER NOT NULL,
	media_id INTEGER NOT NULL,
	review_id INTEGER NOT NULL,
	message TEXT NOT NULL,
	is_read BOOLEAN DEFAULT FALSE,
	created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
	CONSTRAINT fk_notification_user
		FOREIGN KEY (user_id) REFERENCES users(user_id),
	CONSTRAINT fk_notification_media
		FOREIGN KEY (media_id) REFERENCES media(media_id),
	CONSTRAINT fk_notification_review
		FOREIGN KEY (review_id) REFERENCES reviews(review_id)
);