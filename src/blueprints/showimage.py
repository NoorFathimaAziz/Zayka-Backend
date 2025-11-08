from flask import Flask, Blueprint,request
from flask import Flask, request, send_from_directory, jsonify,current_app
import os

showimage_blueprint = Blueprint("showimage", __name__)



# endpoint =  to view img on browser  -  http://127.0.0.1:5000/showimage/food_7.png


# @showimage_blueprint.route('/assets/<filename>')
@showimage_blueprint.route('/<filename>', methods=['GET'])
def serve_image(filename):
    print("hi")
    backend_root = os.path.abspath(os.path.join(current_app.root_path, '..'))
    print(backend_root)
    # print("hi2")
    assets_folder = os.path.join(backend_root, 'assets')
    print(assets_folder)
    return send_from_directory(assets_folder, filename)


