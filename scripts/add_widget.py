import os

PKG = "in.alhilal.auqatenamaz"
JAVA_DIR = "android/app/src/main/java/in/alhilal/auqatenamaz"
RES = "android/app/src/main/res"

os.makedirs(JAVA_DIR, exist_ok=True)
os.makedirs(RES + "/layout", exist_ok=True)
os.makedirs(RES + "/xml", exist_ok=True)
os.makedirs(RES + "/drawable", exist_ok=True)

java = '''package in.alhilal.auqatenamaz;

import android.app.PendingIntent;
import android.appwidget.AppWidgetManager;
import android.appwidget.AppWidgetProvider;
import android.content.Context;
import android.content.Intent;
import android.widget.RemoteViews;

import java.util.Calendar;
import java.util.TimeZone;

public class PrayerWidget extends AppWidgetProvider {
    private static final String[] NAMES = {"فجر", "ظہر", "عصر", "مغرب", "عشاء"};
    private static final int[] TIMES = {6 * 60 + 40, 14 * 60, 16 * 60 + 15, 17 * 60 + 35, 19 * 60 + 45};
    private static final String[] LABELS = {"6:40 AM", "2:00 PM", "4:15 PM", "5:35 PM", "7:45 PM"};
    private static final int[] ROW_IDS = {R.id.w_row0, R.id.w_row1, R.id.w_row2, R.id.w_row3, R.id.w_row4};

    @Override
    public void onUpdate(Context context, AppWidgetManager manager, int[] ids) {
        for (int id : ids) {
            RemoteViews views = new RemoteViews(context.getPackageName(), R.layout.widget_prayer);

            Calendar cal = Calendar.getInstance(TimeZone.getTimeZone("Asia/Kolkata"));
            int now = cal.get(Calendar.HOUR_OF_DAY) * 60 + cal.get(Calendar.MINUTE);
            int nextIdx = 0;
            int remain = TIMES[0] + 1440 - now;
            for (int i = 0; i < TIMES.length; i++) {
                if (TIMES[i] > now) { nextIdx = i; remain = TIMES[i] - now; break; }
            }
            int rh = remain / 60, rm = remain % 60;
            String remainText = rh > 0 ? rh + " گھنٹہ " + rm + " منٹ" : rm + " منٹ";
            views.setTextViewText(R.id.w_next, "اگلی نماز: " + NAMES[nextIdx] + " — باقی " + remainText);

            for (int i = 0; i < NAMES.length; i++) {
                views.setTextViewText(ROW_IDS[i], NAMES[i] + "   " + LABELS[i]);
                views.setTextColor(ROW_IDS[i], i == nextIdx ? 0xFFF3D97B : 0xFFFFFFFF);
            }

            Intent intent = new Intent(context, MainActivity.class);
            PendingIntent pending = PendingIntent.getActivity(
                    context, 0, intent,
                    PendingIntent.FLAG_UPDATE_CURRENT | PendingIntent.FLAG_IMMUTABLE);
            views.setOnClickPendingIntent(R.id.w_root, pending);

            manager.updateAppWidget(id, views);
        }
    }
}
'''

rows = "\n".join(
    '    <TextView android:id="@+id/w_row%d" android:layout_width="match_parent" '
    'android:layout_height="wrap_content" android:gravity="center" android:textColor="#FFFFFF" '
    'android:textSize="16sp" android:paddingTop="3dp" android:paddingBottom="3dp" />' % i
    for i in range(5)
)

layout = '''<?xml version="1.0" encoding="utf-8"?>
<LinearLayout xmlns:android="http://schemas.android.com/apk/res/android"
    android:id="@+id/w_root"
    android:layout_width="match_parent"
    android:layout_height="match_parent"
    android:background="@drawable/widget_bg"
    android:gravity="center_horizontal"
    android:orientation="vertical"
    android:padding="14dp">

    <TextView
        android:layout_width="wrap_content"
        android:layout_height="wrap_content"
        android:text="اوقاتِ نماز کا چارٹ"
        android:textColor="#F3D97B"
        android:textSize="19sp"
        android:textStyle="bold" />

    <TextView
        android:layout_width="wrap_content"
        android:layout_height="wrap_content"
        android:text="مسجد حاجی میؤ خاں | جامعہ صدیقیہ عین العلوم، نوح"
        android:textColor="#D8EFE4"
        android:textSize="12sp" />

    <TextView
        android:id="@+id/w_next"
        android:layout_width="wrap_content"
        android:layout_height="wrap_content"
        android:paddingTop="6dp"
        android:paddingBottom="6dp"
        android:textColor="#F3D97B"
        android:textSize="14sp" />

''' + rows + '''

    <TextView
        android:layout_width="wrap_content"
        android:layout_height="wrap_content"
        android:paddingTop="6dp"
        android:text="محمد ذاکر ساحل"
        android:textColor="#F3D97B"
        android:textSize="13sp" />
</LinearLayout>
'''

info = '''<?xml version="1.0" encoding="utf-8"?>
<appwidget-provider xmlns:android="http://schemas.android.com/apk/res/android"
    android:minWidth="250dp"
    android:minHeight="220dp"
    android:targetCellWidth="4"
    android:targetCellHeight="3"
    android:updatePeriodMillis="1800000"
    android:initialLayout="@layout/widget_prayer"
    android:resizeMode="horizontal|vertical"
    android:widgetCategory="home_screen"
    android:description="@string/app_name" />
'''

bg = '''<?xml version="1.0" encoding="utf-8"?>
<shape xmlns:android="http://schemas.android.com/apk/res/android" android:shape="rectangle">
    <corners android:radius="22dp" />
    <solid android:color="#06392B" />
    <stroke android:width="2dp" android:color="#C9A227" />
</shape>
'''

with open(JAVA_DIR + "/PrayerWidget.java", "w") as f:
    f.write(java)
with open(RES + "/layout/widget_prayer.xml", "w") as f:
    f.write(layout)
with open(RES + "/xml/widget_prayer_info.xml", "w") as f:
    f.write(info)
with open(RES + "/drawable/widget_bg.xml", "w") as f:
    f.write(bg)

manifest_path = "android/app/src/main/AndroidManifest.xml"
with open(manifest_path) as f:
    manifest = f.read()

receiver = '''
        <receiver
            android:name=".PrayerWidget"
            android:exported="true"
            android:label="اوقاتِ نماز">
            <intent-filter>
                <action android:name="android.appwidget.action.APPWIDGET_UPDATE" />
            </intent-filter>
            <meta-data
                android:name="android.appwidget.provider"
                android:resource="@xml/widget_prayer_info" />
        </receiver>
'''
if "PrayerWidget" not in manifest:
    manifest = manifest.replace("</application>", receiver + "    </application>")
    with open(manifest_path, "w") as f:
        f.write(manifest)

print("widget added")
