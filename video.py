# Write your video Class here
import csv


class Video:
    def __init__(self, id, title,rating ,release_year ,copies_available):
        self.id = id
        self.title = title
        self.rating = rating
        self.release_year = release_year
        self.copies_available = copies_available

    def __str__(self):
        return f"Video(ID: {self.id}, Title: {self.title}, Rating: {self.rating}, Release Year: {self.release_year}, Copies: {self.copies_available})"

    @classmethod
    def all_videos(cls):
        with open ('../data/videos.csv', 'r', encoding = 'utf-8') as f:
            reader = csv.DictReader(f)

            list_of_video_dicts = list(reader)

        list_of_videos = []

        for video_dict in list_of_video_dicts:
            new_video = cls(**video_dict)

            list_of_videos.append(new_video)

        return list_of_videos
    
all_videos_list = Video.all_videos()
print("### Video Inventory###")
for video in all_videos_list:
    print(video)



