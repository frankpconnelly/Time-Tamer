import csv
from datetime import datetime
import os

# cd C:\AppDevelopment\TimeTamer
# python -m venv .venv
# .venv\Scripts\activate

csv_directory = r"C:\AppDevelopment\TimeTamer\CSVs"

import csv
from datetime import datetime
import os

class DataManager:
    def __init__(self, window_times, category_manager):
        self.window_times = window_times
        self.category_manager = category_manager
        
        # Define the CSV directory path
        self.csv_dir = csv_directory
        
        # Create the directory if it doesn't exist
        if not os.path.exists(self.csv_dir):
            os.makedirs(self.csv_dir)
            
        # Create filename with timestamp
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"TimeTamer_{timestamp}.csv"
        
        # Create full file path
        self.output_file = os.path.join(self.csv_dir, filename)

    def prepare_data(self, total_duration):
        enhanced_data = []
        
        for window, data in self.window_times.items():
            try:
                process = data["process"]
                duration = data["duration"]
                url = data.get("url")  # Get URL if available
                last_active = datetime.strptime(data["last_active"], "%Y-%m-%d %H:%M:%S")
                
                percentage = (duration / total_duration * 100) if total_duration > 0 else 0
                category = self.category_manager.get_website_category(window, process, url)
                
                enhanced_data.append({
                    "window_title": window,
                    "process_name": process,
                    "url": url,  # Include URL in output
                    "category": category,
                    "duration_sec": round(duration, 2),
                    "duration_min": round(duration / 60, 2),
                    "percent_of_total": round(percentage, 2),
                    "last_active": data["last_active"],
                    "day_of_week": last_active.strftime("%A"),
                    "hour_of_day": last_active.hour
                })
            except Exception as e:
                print(f"Error processing window {window}: {e}")
                continue

        enhanced_data.sort(key=lambda x: x["duration_sec"], reverse=True)
        return enhanced_data

    def save_to_csv(self):
        total_duration = sum(data["duration"] for data in self.window_times.values())
        
        # Get enhanced data and category summaries
        enhanced_data = self.prepare_data(total_duration)
        category_summary = self._calculate_category_summary(enhanced_data)
        
        # Write to CSV with all sections
        self._write_csv_file(enhanced_data, category_summary, total_duration)

    def prepare_data(self, total_duration):
        enhanced_data = []
        
        for window, data in self.window_times.items():
            try:
                process = data["process"]
                duration = data["duration"]
                last_active = datetime.strptime(data["last_active"], "%Y-%m-%d %H:%M:%S")
                
                percentage = (duration / total_duration * 100) if total_duration > 0 else 0
                category = self.category_manager.get_website_category(window, process)
                
                enhanced_data.append({
                    "window_title": window,
                    "process_name": process,
                    "category": category,
                    "duration_sec": round(duration, 2),
                    "duration_min": round(duration / 60, 2),
                    "percent_of_total": round(percentage, 2),
                    "last_active": data["last_active"],
                    "day_of_week": last_active.strftime("%A"),
                    "hour_of_day": last_active.hour
                })
            except Exception as e:
                print(f"Error processing window {window}: {e}")
                continue

        # Sort data by duration
        enhanced_data.sort(key=lambda x: x["duration_sec"], reverse=True)
        return enhanced_data

    def _calculate_category_summary(self, enhanced_data):
        category_times = {}
        
        total_duration = sum(item["duration_sec"] for item in enhanced_data)
        
        # Calculate times for categories
        for item in enhanced_data:
            category = item["category"]
            duration = item["duration_sec"]
            
            category_times[category] = category_times.get(category, 0) + duration
        
        # Convert to list of dicts with percentages
        category_summary = {
            "detailed": [
                {
                    "category": cat,
                    "duration": duration,
                    "percentage": (duration / total_duration * 100) if total_duration > 0 else 0
                }
                for cat, duration in sorted(category_times.items(), key=lambda x: x[1], reverse=True)
            ]
        }
        
        return category_summary

    def _write_csv_file(self, enhanced_data, category_summary, total_duration):
        try:
            with open(self.output_file, 'w', newline='', encoding='utf-8-sig') as file:
                writer = csv.writer(file)
                
                # Write Category Breakdown and Detailed Activity Log headers
                writer.writerow(
                    [
                        "Category", 
                        "Hours", 
                        "Percentage", 
                        "", 
                        "Window Title", 
                        "Process Name", 
                        "Category", 
                        "Duration (min)", 
                        "% of Total Time", 
                        "Last Active", 
                        "Day of Week", 
                        "Hour", 
                        "", 
                        "Total Time (hours)", 
                        f"{total_duration/3600:.2f}"
                    ]
                )
                
                # Write categories and activity data side by side
                first_row = True
                for i in range(max(len(category_summary["detailed"]), len(enhanced_data))):
                    row = ["", "", "", ""]  # Initialize with empty cells for spacing
                    
                    # Add category data if available
                    if i < len(category_summary["detailed"]):
                        cat = category_summary["detailed"][i]
                        row[0] = cat["category"]
                        row[1] = f"{cat['duration']/3600:.2f}"
                        row[2] = f"{cat['percentage']:.2f}%"
                    
                    # Add activity data if available, starting at the correct column
                    if i < len(enhanced_data):
                        activity = enhanced_data[i]
                        row.extend([
                            activity["window_title"],
                            activity["process_name"],
                            activity["category"],
                            f"{activity['duration_min']:.1f}",
                            f"{activity['percent_of_total']:.2f}%",
                            activity["last_active"],
                            activity["day_of_week"],
                            activity["hour_of_day"]
                        ])
                        
                        # Add Start Time on the first row after the hour column
                        if first_row:
                            row.extend(["", "Start Time", enhanced_data[-1]["last_active"]])
                            first_row = False
                        # Add End Time on the second row after the hour column
                        elif i == 1:
                            row.extend(["", "End Time", enhanced_data[0]["last_active"]])
                        else:
                            row.extend(["", "", ""])
                    
                    writer.writerow(row)

                print(f"Data saved to {self.output_file}")
        except Exception as e:
            print(f"Error saving to CSV: {e}")